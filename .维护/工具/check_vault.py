from __future__ import annotations

import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[2]
IGNORED_PARTS = {".git", ".obsidian", ".维护", ".阅读数据", ".备份", ".归档", ".lark-sync-tmp-assets", "tmp"}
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
}
RAW_NOTE_NAMES = {"关卡策划模拟面试记录.md"}
WIKI_LINK = re.compile(r"!?(?P<link>\[\[([^\]]+)\]\])")
MARKDOWN_LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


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
    target = unquote(target.split("#", 1)[0].split("^", 1)[0]).strip()
    if not target:
        return []

    raw = Path(target)
    with_suffix = raw if raw.suffix else raw.with_suffix(".md")
    candidates: list[Path] = []

    if target.startswith(("./", "../")):
        candidates.append((source.parent / with_suffix).resolve())
    elif "/" in target or "\\" in target:
        candidates.append((ROOT / with_suffix).resolve())
        candidates.append((source.parent / with_suffix).resolve())
    else:
        candidates.extend(by_stem.get(raw.stem.casefold(), []))

    return list(dict.fromkeys(candidates))


def resolve_markdown_link(source: Path, target: str) -> Path | None:
    target = unquote(target.strip().strip("<>"))
    if not target or target.startswith(("http://", "https://", "mailto:", "obsidian://", "#")):
        return None
    target = target.split("#", 1)[0]
    return (source.parent / target).resolve()


def main() -> int:
    files = markdown_files()
    by_stem: dict[str, list[Path]] = defaultdict(list)
    for path in files:
        by_stem[path.stem.casefold()].append(path.resolve())

    errors: list[str] = []
    warnings: list[str] = []
    inbound: Counter[Path] = Counter()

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

        for match in WIKI_LINK.finditer(text):
            payload = match.group(2).split("|", 1)[0].strip()
            candidates = candidates_for_wiki(path, payload, by_stem)
            existing = [candidate for candidate in candidates if candidate.exists()]
            if not existing:
                errors.append(f"BROKEN_WIKI {relative}: [[{payload}]]")
            elif len(existing) == 1:
                inbound[existing[0]] += 1

        for match in MARKDOWN_LINK.finditer(text):
            target = resolve_markdown_link(path, match.group(1))
            if target is None:
                continue
            if not target.exists():
                errors.append(f"BROKEN_MD {relative}: ({match.group(1)})")
            else:
                inbound[target] += 1

    duplicate_stems = {
        stem: paths
        for stem, paths in by_stem.items()
        if len(paths) > 1 and stem != "readme"
    }
    for stem, paths in sorted(duplicate_stems.items()):
        joined = ", ".join(str(path.relative_to(ROOT)) for path in paths)
        warnings.append(f"DUPLICATE_TITLE {stem}: {joined}")

    print(f"Markdown files: {len(files)}")
    print(f"Errors: {len(errors)}")
    print(f"Warnings: {len(warnings)}")
    for item in errors:
        print(item)
    for item in warnings:
        print(item)

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
