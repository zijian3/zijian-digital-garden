"""Import Feishu documents as categorized Markdown without keeping source exports."""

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

from organize_feishu import PROJECT, REFERENCE_ONLY, build_view
from repair_feishu_xlsx_dimensions import repair as repair_xlsx_dimensions


ROOT = Path(__file__).resolve().parents[1]
FORMATS = {
    "docx": ("markdown",),
    "doc": ("docx",),
    "sheet": ("xlsx",),
    "bitable": ("base",),
    "slides": ("pptx",),
}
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


def localize_markdown(cli, source, key, temporary):
    media = {(match.group(1), "media") for match in MEDIA_RE.finditer(source)}
    media.update((match.group(1), "whiteboard") for match in WHITEBOARD_RE.finditer(source))
    if not media:
        return source, {}
    media_dir = temporary / key[:16]
    media_dir.mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = {item: pool.submit(download_media, cli, item[0], item[1], media_dir) for item in media}
        assets = {item: future.result() for item, future in futures.items()}
    names = {item: f"_assets/{key[:12]}/{path.name}" for item, path in assets.items()}
    source = MEDIA_RE.sub(lambda match: names[(match.group(1), "media")], source)
    source = WHITEBOARD_RE.sub(
        lambda match: f"![画板]({names[(match.group(1), 'whiteboard')]})", source
    )
    return source, {names[item]: path for item, path in assets.items()}


def sync(cli, items):
    counts = {"exported": 0, "skipped": 0, "failed": 0}
    with tempfile.TemporaryDirectory(prefix=".lark-sync-tmp-", dir=ROOT) as temp_name:
        temporary = Path(temp_name)
        source_root = temporary / "source"
        source_root.mkdir()
        manifest = {}
        assets = {}
        for item in items:
            try:
                url, kind, title, edited = source_info(cli, item)
                key = hashlib.sha256(url.encode("utf-8")).hexdigest()
                entry = {"title": title, "url": url, "kind": kind, "edited": edited, "files": {}}
                if kind in ("docx", "sheet") and title not in REFERENCE_ONLY:
                    fmt, extension = ("markdown", "md") if kind == "docx" else ("xlsx", "xlsx")
                    output = export(cli, url, kind, fmt, temporary)
                    target = source_root / filename(title, url, extension)
                    if kind == "docx":
                        markdown, downloaded = localize_markdown(
                            cli, output.read_text(encoding="utf-8"), key, temporary
                        )
                        target.write_text(markdown, encoding="utf-8")
                        assets.update(downloaded)
                    else:
                        shutil.copyfile(output, target)
                    entry["files"] = {target.name: ""}
                    counts["exported"] += 1
                else:
                    counts["skipped"] += 1
                manifest[key] = entry
            except Exception as exc:
                counts["failed"] += 1
                print(f"FAILED {item.get('title', '<untitled>')}: {exc}", file=sys.stderr)
        if counts["failed"]:
            print(json.dumps(counts, ensure_ascii=False))
            return 1
        (source_root / ".sync-manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        for relative, asset in assets.items():
            target = PROJECT / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists() and target.read_bytes() != asset.read_bytes():
                print(f"LOCAL ASSET PRESERVED: {relative}")
            elif not target.exists():
                shutil.copyfile(asset, target)
        build_view(source_root)
    print(json.dumps(counts, ensure_ascii=False))
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Count matching documents without exporting")
    args = parser.parse_args()
    try:
        cli = cli_path()
        items = search_all(cli)
        print(f"Found {len(items)} documents originally created by the signed-in Feishu user")
        if args.dry_run:
            types = Counter((item.get("result_meta") or {}).get("doc_types") or item.get("entity_type") or "unknown"
                            for item in items)
            print(json.dumps(types, ensure_ascii=False, sort_keys=True))
            return 0
        return sync(cli, items)
    except Exception as exc:
        print(f"Sync stopped: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
