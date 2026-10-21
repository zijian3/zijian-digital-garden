"""One-way export of documents originally created by the signed-in Feishu user."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import hashlib
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import urlsplit

from repair_feishu_xlsx_dimensions import repair as repair_xlsx_dimensions
from render_feishu_spreadsheets import render_all
from organize_feishu import build_view


ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "麦琪的花园项目" / "原始导出"
MANIFEST = DEST / ".sync-manifest.json"
FORMATS = {
    "docx": ("markdown", "docx"),
    "doc": ("docx",),
    "sheet": ("xlsx",),
    "bitable": ("base",),
    "slides": ("pptx",),
}
EXTENSIONS = {"markdown": "md", "docx": "docx", "xlsx": "xlsx", "base": "base", "pptx": "pptx"}
SEARCH_TYPES = "doc,docx,sheet,bitable,slides,wiki,mindnote"
MEDIA_RE = re.compile(r"https://feishu\.cn/file/([A-Za-z0-9]+)")
WHITEBOARD_RE = re.compile(r'<whiteboard token="([A-Za-z0-9]+)"\s*(?:/>|></whiteboard>)')


def cli_path():
    name = "lark-cli.cmd" if os.name == "nt" else "lark-cli"
    found = os.environ.get("LARK_CLI") or shutil.which(name)
    if not found and os.name == "nt":
        cache = Path.home() / "AppData/Local/npm-cache/_npx"
        candidates = cache.glob("*/node_modules/.bin/lark-cli.cmd")
        found = next((str(path) for path in sorted(candidates, key=lambda path: path.stat().st_mtime, reverse=True)), None)
    if not found:
        raise RuntimeError(f"{name} was not found; set LARK_CLI to its full path")
    return found


def call_cli(cli, *args):
    result = subprocess.run(
        [cli, *args, "--as", "user", "--format", "json"],
        cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace",
        check=False,
    )
    try:
        payload = json.loads(result.stdout if result.returncode == 0 else result.stderr)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"lark-cli {args[0]} returned non-JSON output (exit {result.returncode})") from exc
    if result.returncode != 0 or payload.get("ok") is False:
        error = payload.get("error", payload)
        raise RuntimeError(f"lark-cli {args[0]}: {error.get('message', error)}; {error.get('hint', '')}")
    return payload.get("data", payload)


def search_all(cli):
    found = {}
    page_token = None
    seen_pages = set()
    while True:
        args = ["drive", "+search", "--query", "", "--created-by-me", "--doc-types", SEARCH_TYPES, "--page-size", "20"]
        if page_token:
            args.extend(["--page-token", page_token])
        page = call_cli(cli, *args)
        if not isinstance(page.get("results"), list):
            raise RuntimeError("Unexpected search response: results is missing")
        for item in page["results"]:
            url = item.get("url") or item.get("doc_url") or (item.get("result_meta") or {}).get("url")
            if not url:
                raise RuntimeError(f"Search result has no URL: {item.get('title', '<untitled>')}")
            found[url] = item
        if not page.get("has_more"):
            return list(found.values())
        page_token = page.get("page_token")
        if not page_token or page_token in seen_pages:
            raise RuntimeError("Search pagination stopped or repeated before the final page")
        seen_pages.add(page_token)


def source_info(cli, item):
    meta = item.get("result_meta") or {}
    url = item.get("url") or item.get("doc_url") or meta.get("url")
    kind = str(item.get("doc_type") or item.get("type") or meta.get("doc_type") or meta.get("doc_types") or "").lower()
    if kind not in FORMATS and kind != "mindnote":
        kind = next((part for part in urlsplit(url).path.split("/") if part in FORMATS or part in ("wiki", "mindnote")), kind)
    title = html.unescape(item.get("title") or meta.get("title") or item.get("title_highlighted") or "未命名")
    if kind == "wiki":
        detail = call_cli(cli, "drive", "+inspect", "--url", url)
        kind = str(detail.get("type") or detail.get("doc_type") or "").lower()
        url = detail.get("url") or url
        title = detail.get("title") or title
    edited = item.get("edit_time") or meta.get("update_time") or item.get("edit_time_iso") or meta.get("update_time_iso")
    return url, kind, title, str(edited or "")


def filename(title, url, extension):
    safe = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", title).strip(" .")[:90] or "未命名"
    suffix = hashlib.sha256(url.encode("utf-8")).hexdigest()[:12]
    return f"{safe}--{suffix}.{extension}"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def export(cli, url, kind, fmt, temporary):
    stem = hashlib.sha256((url + fmt).encode("utf-8")).hexdigest()[:16]
    relative_dir = os.path.relpath(temporary, ROOT)
    result = call_cli(cli, "drive", "+export", "--url", url, "--file-extension", fmt,
                      "--file-name", stem, "--output-dir", relative_dir)
    if result.get("ready") is False:
        raise RuntimeError(f"Export is still processing (ticket {result.get('ticket', 'unknown')})")
    matches = list(temporary.glob(stem + ".*"))
    if len(matches) != 1:
        raise RuntimeError(f"Expected one {fmt} export for {url}, found {len(matches)}")
    if fmt == "xlsx":
        repair_xlsx_dimensions(matches[0], True)
    return matches[0]


def download_media(cli, token, media_type, temporary):
    stem = temporary / f"{media_type}-{token}"
    output = os.path.relpath(stem, ROOT)
    result = subprocess.run(
        [cli, "docs", "+media-download", "--type", media_type, "--token", token,
         "--output", output, "--as", "user", "--format", "json"],
        cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace",
        check=False,
    )
    if result.returncode:
        raise RuntimeError(f"Could not download {media_type} {token}: {result.stderr.strip()}")
    matches = list(temporary.glob(stem.name + ".*"))
    if len(matches) != 1 or matches[0].stat().st_size == 0:
        raise RuntimeError(f"Expected one nonempty download for {media_type} {token}")
    return matches[0]


def localize_markdown(cli, text, key, temporary):
    media = {(match.group(1), "media") for match in MEDIA_RE.finditer(text)}
    media.update((match.group(1), "whiteboard") for match in WHITEBOARD_RE.finditer(text))
    if not media:
        return text, {}

    media_dir = temporary / key[:16]
    media_dir.mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = {item: pool.submit(download_media, cli, item[0], item[1], media_dir) for item in media}
        assets = {item: future.result() for item, future in futures.items()}

    names = {item: f"_assets/{key[:12]}/{path.name}"
             for item, path in assets.items()}
    text = MEDIA_RE.sub(lambda match: names[(match.group(1), "media")], text)
    text = WHITEBOARD_RE.sub(
        lambda match: f"![画板]({names[(match.group(1), 'whiteboard')]})", text
    )
    return text, {names[item]: path for item, path in assets.items()}


def save_manifest(manifest):
    DEST.mkdir(exist_ok=True)
    staged = MANIFEST.with_suffix(".tmp")
    staged.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    staged.replace(MANIFEST)


def sync(cli, items):
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else {}
    counts = {"updated": 0, "incoming": 0, "unchanged": 0, "conflict": 0, "failed": 0}
    with tempfile.TemporaryDirectory(prefix=".lark-sync-tmp-", dir=ROOT) as temp_name:
        temporary = Path(temp_name)
        for item in items:
            try:
                url, kind, title, edited = source_info(cli, item)
                if kind not in FORMATS:
                    raise RuntimeError(f"Unsupported Feishu document type: {kind}")
                key = hashlib.sha256(url.encode("utf-8")).hexdigest()
                previous = manifest.get(key, {})
                names = [filename(title, url, EXTENSIONS[fmt]) for fmt in FORMATS[kind]]
                original_files = previous.get("files", {})
                preserve_local = any(
                    (DEST / name).exists() and sha256(DEST / name) != digest
                    for name, digest in original_files.items()
                ) or any((DEST / name).exists() and name not in original_files for name in names)
                prefix = "_incoming/" if preserve_local else ""
                target_names = [prefix + name for name in names]
                files_field = "incoming_files" if preserve_local else "files"
                edited_field = "incoming_edited" if preserve_local else "edited"
                old_files = previous.get(files_field, {})
                incoming_changed = any(
                    (DEST / name).exists() and sha256(DEST / name) != digest
                    for name, digest in old_files.items()
                ) or any((DEST / name).exists() and name not in old_files for name in target_names)
                if incoming_changed:
                    counts["conflict"] += 1
                    print(f"CONFLICT {title}: incoming copy changed or destination occupied; skipped")
                    continue
                same_source = edited and edited == previous.get(edited_field) and all(
                    (DEST / name).exists() for name in old_files
                ) and all((DEST / name).exists() for name in target_names)
                needs_assets = kind == "docx" and (DEST / target_names[0]).exists() and bool(
                    MEDIA_RE.search((DEST / target_names[0]).read_text(encoding="utf-8")) or
                    WHITEBOARD_RE.search((DEST / target_names[0]).read_text(encoding="utf-8"))
                )
                if same_source and not needs_assets:
                    counts["unchanged"] += 1
                    continue
                outputs = ([DEST / name for name in target_names] if same_source else
                           [export(cli, url, kind, fmt, temporary) for fmt in FORMATS[kind]])
                if kind == "docx":
                    markdown, assets = localize_markdown(
                        cli, outputs[0].read_text(encoding="utf-8"), key, temporary
                    )
                    if assets:
                        staged_markdown = temporary / f"{key[:16]}-localized.md"
                        staged_markdown.write_text(markdown, encoding="utf-8")
                        outputs[0] = staged_markdown
                DEST.mkdir(exist_ok=True)
                hashes = {}
                for output, name in zip(outputs, target_names):
                    target = DEST / name
                    target.parent.mkdir(parents=True, exist_ok=True)
                    if not target.exists() or sha256(target) != sha256(output):
                        if output != target:
                            os.replace(output, target)
                    hashes[name] = sha256(target)
                for name, output in assets.items() if kind == "docx" else ():
                    name = prefix + name
                    target = DEST / name
                    target.parent.mkdir(parents=True, exist_ok=True)
                    os.replace(output, target)
                    hashes[name] = sha256(target)
                manifest[key] = {**previous, "title": title, "url": url, "kind": kind,
                                 edited_field: edited, files_field: hashes}
                save_manifest(manifest)
                for old_name in old_files:
                    if old_name not in hashes and (DEST / old_name).exists():
                        (DEST / old_name).unlink()
                counts["incoming" if preserve_local else "updated"] += 1
                print(f"{'INCOMING' if preserve_local else 'SYNCED'} {title}")
            except Exception as exc:
                counts["failed"] += 1
                print(f"FAILED {item.get('title', '<untitled>')}: {exc}", file=sys.stderr)
    render_all()
    build_view(DEST)
    print(json.dumps(counts, ensure_ascii=False))
    return 1 if counts["failed"] or counts["conflict"] else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="List the number of matching documents without exporting")
    parser.add_argument("--limit", type=int, help="Sync at most this many search results for a trial run")
    args = parser.parse_args()
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be positive")
    try:
        cli = cli_path()
        items = search_all(cli)
        print(f"Found {len(items)} documents originally created by the signed-in Feishu user")
        if args.dry_run:
            types = Counter((item.get("result_meta") or {}).get("doc_types") or item.get("entity_type") or "unknown"
                            for item in items)
            print(json.dumps(types, ensure_ascii=False, sort_keys=True))
            return 0
        return sync(cli, items[:args.limit] if args.limit else items)
    except Exception as exc:
        print(f"Sync stopped: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
