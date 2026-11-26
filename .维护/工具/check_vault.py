from __future__ import annotations

import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[2]
IGNORED_PARTS = {".git", ".obsidian", ".维护", ".阅读数据", ".备份", ".归档", ".lark-sync-tmp-assets", "tmp", ".trash"}
REFERENCE_DIRS = {
    "80-参考目录",
    "80-完整表格",
    "80-配置与目录",
    "80-配置明细",
    "80-完整方案",
    "20-目录",
    "20-配置与明细",
    "30-本地化",
    "40-测试记录",
    "90-证据与审计",
    "90-审计与对照",
    "90-测试记录",
    "90-迭代记录",
    "90-来源与范围",
    "99-数据快照",
    "英文原文",
    "社区中文",
    "中文译文",
    "双语正文",
}
RAW_NOTE_NAMES = {"关卡策划模拟面试记录.md", "关卡策划模拟面试-原始问答与反馈.md", "这是一个平常的夜晚.md"}
WIKI_LINK = re.compile(r"!?(?P<link>\[\[([^\]]+)\]\])")
MARKDOWN_LINK = re.compile(r"!?\[[^\]\n]*\]\((<[^>\n]+>|[^)\n]+)\)")


def prose_only(text: str) -> str:
    """Ignore examples in code fences, inline code, and comments; keep line count."""
    text = re.sub(r"<!--.*?-->", lambda m: "\n" * m[0].count("\n"), text, flags=re.S)
    lines = []
    fence = ""
    for line in text.splitlines():
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if marker:
            run = marker[1]
            if not fence:
                fence = run
            elif run[0] == fence[0] and len(run) >= len(fence):
                fence = ""
            lines.append("")
        elif fence:
            lines.append("")
        else:
            lines.append(re.sub(r"(`+).*?\1", "", line))
    return "\n".join(lines)


def wiki_target(payload: str) -> str:
    # Obsidian escapes the alias pipe inside Markdown tables.
    return payload.split("|", 1)[0].removesuffix("\\").strip()


def is_ignored(path: Path) -> bool:
    return any(part in IGNORED_PARTS for part in path.relative_to(ROOT).parts)


def is_reference(relative: Path) -> bool:
    return (
        any(part in REFERENCE_DIRS for part in relative.parts)
        or relative.name.endswith("-完整方案.md")
        or relative.parent.name == "20-目录"
    )


def markdown_files() -> list[Path]:
    return [
        path
        for path in ROOT.rglob("*.md")
        if not is_ignored(path)
    ]


def candidates_for_wiki(source: Path, target: str, by_stem: dict[str, list[Path]]) -> list[Path]:
    target = unquote(target.split("#", 1)[0]).strip()
    if not target:
        return [source.resolve()]

    raw = Path(target)
    # A dot may belong to a note title (e.g. "2.1 设计"), rather than an extension.
    names = [raw] if raw.suffix.casefold() == ".md" else [raw, Path(str(raw) + ".md")]
    candidates: list[Path] = []

    if target.startswith(("./", "../")):
        candidates.extend((source.parent / name).resolve() for name in names)
    elif "/" in target or "\\" in target:
        candidates.extend((ROOT / name).resolve() for name in names)
        candidates.extend((source.parent / name).resolve() for name in names)
    else:
        for parent in [source.parent, ROOT]:
            local = [(parent / name).resolve() for name in names]
            existing = [path for path in local if path.exists()]
            if existing:
                return existing
        key = target[:-3] if target.lower().endswith(".md") else target
        candidates.extend(by_stem.get(key.casefold(), []))

    return list(dict.fromkeys(candidates))


def resolve_markdown_link(source: Path, target: str) -> Path | None:
    target = unquote(target.strip())
    if not target.startswith("<"):
        target = re.sub(r'\s+["\'].*["\']$', '', target)
    target = target.strip("<>")
    if not target or target.startswith("#"):
        return None
    if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) and not re.match(r"^[a-zA-Z]:[/\\]", target):
        return None
    target = target.split("#", 1)[0]
    return (source.parent / target).resolve()


def main() -> int:
    files = markdown_files()
    by_stem: dict[str, list[Path]] = defaultdict(list)
    for path in files:
        by_stem[path.stem.casefold()].append(path.resolve())

    # Media may also be referenced by its bare filename.
    for path in ROOT.rglob("*"):
        if path.is_file() and path.suffix.lower() != ".md" and not is_ignored(path):
            by_stem[path.name.casefold()].append(path.resolve())

    errors: list[str] = []
    warnings: list[str] = []
    inbound: Counter[Path] = Counter()
    checked_links = 0
    checked_embeds = 0

    for path in files:
        relative = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8-sig")

        first_content = next((line for line in text.splitlines() if line.strip()), "")
        if "模板" not in relative.parts and first_content and not first_content.startswith(("# ", "---")):
            warnings.append(f"NO_H1 {relative}")

        if not is_reference(relative) and path.name not in RAW_NOTE_NAMES:
            blank_run = 0
            for line_number, line in enumerate(text.splitlines(), start=1):
                if not line.strip():
                    blank_run += 1
                    if blank_run == 3:
                        warnings.append(f"EXCESSIVE_BLANKS {relative}:{line_number - 2}")
                    continue

                blank_run = 0
                if not line.lstrip().startswith("|") and len(line) > 500:
                    warnings.append(
                        f"LONG_PARAGRAPH {relative}:{line_number} ({len(line)} chars)"
                    )
                if not line.lstrip().startswith("|") and line.count("<br>") >= 3:
                    warnings.append(
                        f"HTML_BREAK_CHAIN {relative}:{line_number} ({line.count('<br>')} breaks)"
                    )
                if re.match(r"^## Sheet\d*\s*$", line):
                    warnings.append(f"SHEET_EXPORT_IN_BODY {relative}:{line_number}")

        if (
            path.stat().st_size > 50 * 1024
            and not is_reference(relative)
            and path.name not in RAW_NOTE_NAMES
        ):
            warnings.append(f"LARGE_HUMAN_NOTE {relative} ({path.stat().st_size // 1024} KB)")

        prose = prose_only(text)
        for match in WIKI_LINK.finditer(prose):
            payload = wiki_target(match.group(2))
            candidates = candidates_for_wiki(path, payload, by_stem)
            existing = [candidate for candidate in candidates if candidate.exists()]
            checked_links += 1
            checked_embeds += match[0].startswith("!")
            if not existing:
                errors.append(f"BROKEN_WIKI {relative}: [[{payload}]]")
            elif len(existing) == 1:
                inbound[existing[0]] += 1
            else:
                warnings.append(f"AMBIGUOUS_WIKI {relative}: [[{payload}]]，应补完整路径")

        for match in MARKDOWN_LINK.finditer(prose):
            target = resolve_markdown_link(path, match.group(1))
            if target is None:
                continue
            checked_links += 1
            checked_embeds += match[0].startswith("!")
            if not target.exists():
                errors.append(f"BROKEN_MD {relative}: ({match.group(1)})")
            else:
                inbound[target] += 1

    duplicate_stems = {
        stem: paths
        for stem, paths in by_stem.items()
        if len(paths) > 1 and stem != "readme"
    }
    book_title_groups = 0
    for stem, paths in sorted(duplicate_stems.items()):
        if all(path.is_relative_to(ROOT / '书架/01-书籍') for path in paths):
            book_title_groups += 1
            continue
        joined = ", ".join(str(path.relative_to(ROOT)) for path in paths)
        warnings.append(f"DUPLICATE_TITLE {stem}: {joined}")

    for path in ROOT.rglob("*.base"):
        if is_ignored(path):
            continue
        if re.fullmatch(r"\s*views:\s*-\s*type:\s*table\s*name:\s*视图\s*", path.read_text(encoding="utf-8-sig")):
            warnings.append(f"EMPTY_BASE {path.relative_to(ROOT)}")

    old_snapshots = ROOT / "04-游戏设计/90-历史记录"
    if old_snapshots.exists():
        warnings.append("VISIBLE_BACKUPS 04-游戏设计/90-历史记录：整理副本应退出日常检索")

    print(f"Markdown files: {len(files)}")
    print(f"Errors: {len(errors)}")
    print(f"Warnings: {len(warnings)}")
    print(f"Local links checked: {checked_links} (embeds: {checked_embeds})")
    print(f"Book reference title groups: {book_title_groups} (translations/book entries; ambiguous links still reported)")
    print("Scope: local file/media existence; external URLs, headings, and project implementation are not validated.")
    for item in errors:
        print(item)
    for item in warnings:
        print(item)

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
