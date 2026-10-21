"""Keep Feishu exports intact while building a clean, categorized reading view."""

import argparse
import hashlib
import html
import json
from pathlib import Path
import re
from zipfile import ZipFile

from render_feishu_spreadsheets import (
    SHEET_NS, cell_text, shared_strings, sheet_hyperlinks, sheet_paths, xml_from,
)


ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "麦琪的花园项目"
ARCHIVE = PROJECT / "原始导出"
MANIFEST = ARCHIVE / ".sync-manifest.json"
VIEW_MANIFEST = ARCHIVE / ".reading-view-manifest.json"
OLD_MANIFEST = PROJECT / ".sync-manifest.json"
ARCHIVE_DIRS = ("_assets", "_incoming", "_表格预览")

CATEGORIES = {
    "地区与关卡": {
        "【麦琪的花园】玩法设计框架", "平原地区玩法设计策划案", "平原地区玩法流程设计",
        "平原地区生态资源", "雪原玩法策划案", "雪原小镇规划", "雪原&沙漠地区玩法流程",
        "沙漠玩法策划案", "丛林玩法策划案", "动态天气系统策划案", "区域认知优化",
        "关卡拆分", "内容梳理", "洞穴PCG生成功能策划案", "洞穴轨道生成功能策划案",
        "预制地图程序填充功能策划案", "预制地图蔓延填充功能策划案",
        "随机放置物生成策划案", "谜题玩法策划案", "场景陷阱玩法策划案",
        "拟态怪玩法策划案", "传送石碑玩法策划案", "灾厄裂缝玩法策划案",
        "Boss召唤玩法策划案", "裂隙探测器UI", "冰龙", "终局玩法思考",
        "NPC区域填充", "群落资源",
    },
    "玩法与系统": {
        "《麦琪的花园》子玩法清单", "种植玩法策划案", "种植玩法思维导图",
        "抓虫玩法策划案", "渔获", "畜牧优化", "食物腐败策划案", "自动化",
        "魔素自动化", "自动化机关&谜题房间随想", "自动化UI控件", "工作台",
        "工作台分工", "营地升级节奏以及相关投放修改同步", "告示板招募功能策划案",
        "祭坛系统迭代", "祭坛系统迭代策划案", "任务奖励", "任务流程",
        "图鉴系统优化", "科技树解锁？", "玩法思考", "流派职业思考",
    },
    "道具与数值": {
        "采集等级与分层掉落策划案", "道具生成系统", "迭代十一道具设计",
        "杂项道具设计", "附魔玩法策划案", "装备梳理", "战斗数值",
        "战斗数值方案与落地状态（S1-S3 / 裂隙）", "玩法机制语义原子库",
        "BUFF表现梳理", "属性价值对应", "家具获取配方梳理",
        "equipment_design_total_v13",
    },
    "配置与工具": {
        "DT_Items Icon 全量审计", "DT_Items Icon 命名对照表",
        "道具排序功能策划案", "文本修改本地化同步", "放置物发光和特效列表",
        "放置物发光和特效添加地上/地下判断条件功能策划案",
    },
}

REFERENCE_ONLY = {
    "包体体验&BUG反馈", "场景美术需求", "外包美术需求03", "美术需求",
    "音效新增&优化整理", "主角能力集动画反馈梳理", "生态群落美术资产清单",
    "词条测试统计", "事件点测试统计", "配方合成测试", "缺失Icon",
    "合并Logs", "奈斯拆解", "知识问答", "迭代十查漏补缺",
    "DT_ItemPoints", "EquipmentAffixConnected_Readable_2026-10-21",
}

NAME_OVERRIDES = {
    "4b1de5b659b2": "谜题玩法策划案（玩法概述）",
    "bd8911186c21": "谜题玩法策划案（问题清单）",
    "9b4acac0abee": "道具生成系统（画板）",
    "0d6b25531265": "道具生成系统（配置表）",
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def safe_name(title):
    return re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", title).strip(" .") or "未命名"


def category_for(title):
    return next((name for name, titles in CATEGORIES.items() if title in titles), "待分类")


def markdown_body(raw, title):
    body = re.sub(r"\A<title>[^\n]*</title>\s*", "", raw)
    body = re.sub(r"\A#\s+" + re.escape(title) + r"\s*\n?", "", body)
    lines = [(re.sub(r"[ \t]{2,}$", "<br>", line).rstrip() if line.strip() else "")
             for line in body.splitlines()]
    return "\n".join(lines).strip()


def render_docx(source, title, display, url):
    body = markdown_body(source.read_text(encoding="utf-8"), title)
    if not body:
        return None
    body = re.sub(r"(?<=\]\()_assets/", "../原始导出/_assets/", body)
    raw_docx = source.with_suffix(".docx")
    links = [f"[飞书原件]({url})"]
    if raw_docx.exists():
        links.append(f"[DOCX 备份](../原始导出/{raw_docx.name})")
    return f"# {display}\n\n{' · '.join(links)}\n\n{body}\n"


def render_sheet(source, display, url):
    lines = [f"# {display}", "", f"[飞书原件]({url}) · [XLSX 备份](../原始导出/{source.name})",
             "", "> 按工作表和原始行序整理的文字版；公式结果、图片和版式请看 XLSX 备份。", ""]
    count = 0
    with ZipFile(source) as archive:
        strings = shared_strings(archive)
        for sheet_name, sheet_path in sheet_paths(archive):
            sheet = xml_from(archive, sheet_path)
            hyperlinks = sheet_hyperlinks(archive, sheet, sheet_path)
            sheet_lines = []
            for row in sheet.findall(f".//{{{SHEET_NS}}}sheetData/{{{SHEET_NS}}}row"):
                values = []
                for cell in row.findall(f"{{{SHEET_NS}}}c"):
                    value = cell_text(cell, strings).strip()
                    target = hyperlinks.get(cell.get("r", ""))
                    if target and target not in value:
                        value += f"\n链接：{target}"
                    if value:
                        values.append(html.escape(value, quote=False).replace("\n", "<br>").replace("|", "\\|"))
                        count += 1
                if values:
                    sheet_lines.append("- " + "；".join(values))
            if sheet_lines:
                lines.extend([f"## {sheet_name}", "", *sheet_lines, ""])
        media = sum(name.startswith("xl/media/") for name in archive.namelist())
    if not count:
        return None
    if media:
        lines.extend([f"原始表格包含 {media} 个图片文件，图片位置请在 XLSX 中查看。", ""])
    return "\n".join(lines)


def planned_notes(manifest, source_root):
    notes = {}
    skipped = {"empty": [], "reference": [], "snapshot": []}
    for key, item in manifest.items():
        kind = item.get("kind")
        title = item.get("title", "未命名")
        if kind not in ("docx", "sheet"):
            skipped["snapshot"].append(title)
            continue
        if title in REFERENCE_ONLY:
            skipped["reference"].append(title)
            continue
        extension = ".md" if kind == "docx" else ".xlsx"
        sources = [source_root / name for name in item.get("files", {}) if name.endswith(extension)]
        if len(sources) != 1 or not sources[0].exists():
            raise ValueError(f"Missing or ambiguous export for {title}: {sources}")
        display = NAME_OVERRIDES.get(key[:12], title)
        category = category_for(title)
        target = Path(category) / (safe_name(display) + ".md")
        if target in notes:
            for suffix in ("补充", "另一份", "第三份", "第四份", "第五份"):
                candidate = Path(category) / (safe_name(f"{display}（{suffix}）") + ".md")
                if candidate not in notes:
                    display += f"（{suffix}）"
                    target = candidate
                    break
            else:
                raise ValueError(f"Too many same-title exports: {title}")
        content = (render_docx(sources[0], title, display, item["url"]) if kind == "docx"
                   else render_sheet(sources[0], display, item["url"]))
        if content is None:
            skipped["empty"].append(title)
            continue
        notes[target] = content
    return notes, skipped


def index_note(notes, skipped):
    lines = ["# 麦琪的花园项目", "", "[[求职整理/README|求职整理与精选案例]] · [[我的项目工作记录]]", "",
             "以下是飞书资料的阅读版，按主题归类，文件名不带导出编号。策划内容不等于已上线内容；需要核对完整表格、图片或公式时，打开笔记顶部的原件链接。", ""]
    for category in CATEGORIES:
        paths = sorted((path for path in notes if path.parts[0] == category), key=lambda path: path.stem)
        if not paths:
            continue
        lines.extend([f"## {category}", ""])
        lines.extend(f"- [[麦琪的花园项目/{path.as_posix()}|{path.stem}]]" for path in paths)
        lines.append("")
    other = sorted((path for path in notes if path.parts[0] == "待分类"), key=lambda path: path.stem)
    if other:
        lines.extend(["## 待分类", ""])
        lines.extend(f"- [[麦琪的花园项目/{path.as_posix()}|{path.stem}]]" for path in other)
        lines.append("")
    lines.extend(["## 备查", "", f"{len(skipped['empty'])} 份空白或只有标题的导出、"
                  f"{len(skipped['reference'])} 份测试/美术/维护资料及 "
                  f"{len(skipped['snapshot'])} 份多维表格快照没有生成阅读版。"
                  "这些原件统一留在 `原始导出/`，完整表格可从 "
                  "[[麦琪的花园项目/原始导出/_表格预览/索引.md|原始表格索引]] 追溯。", ""])
    return "\n".join(lines)


def build_view(source_root, dry_run=False):
    manifest = json.loads((source_root / ".sync-manifest.json").read_text(encoding="utf-8"))
    notes, skipped = planned_notes(manifest, source_root)
    notes[Path("README.md")] = index_note(notes, skipped)
    if dry_run:
        print(f"Would build {len(notes) - 1} reading notes: " + ", ".join(
            f"{category}={sum(path.parts[0] == category for path in notes if len(path.parts) > 1)}"
            for category in (*CATEGORIES, "待分类")))
        print("Skipped: " + json.dumps(skipped, ensure_ascii=False))
        return

    previous = json.loads(VIEW_MANIFEST.read_text(encoding="utf-8")) if VIEW_MANIFEST.exists() else {}
    current = {}
    for relative, content in notes.items():
        name = relative.as_posix()
        target = PROJECT / relative
        data = content.encode("utf-8")
        if target.exists() and digest(target.read_bytes()) != previous.get(name):
            print(f"LOCAL EDIT PRESERVED: {name}")
            current[name] = previous.get(name, "")
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists() or target.read_bytes() != data:
            target.write_bytes(data)
        current[name] = digest(data)
    for name, old_hash in previous.items():
        if name not in current:
            target = PROJECT / name
            if target.exists() and digest(target.read_bytes()) == old_hash:
                target.unlink()
    VIEW_MANIFEST.write_text(json.dumps(current, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Built {len(notes) - 1} reading notes")


def migrate(dry_run=False):
    if not OLD_MANIFEST.exists():
        if MANIFEST.exists():
            return
        raise FileNotFoundError("No Feishu manifest found")
    manifest = json.loads(OLD_MANIFEST.read_text(encoding="utf-8"))
    root_files = {name for item in manifest.values() for name in item.get("files", {})
                  if "/" not in name}
    missing = sorted(name for name in root_files if not (PROJECT / name).exists())
    root_files.difference_update(missing)
    occupied = sorted(name for name in root_files if (ARCHIVE / name).exists())
    if occupied:
        raise ValueError(f"Cannot migrate: occupied={occupied}")
    if missing:
        print(f"Manifest references absent exports (preserved as-is): {missing}")
    if dry_run:
        print(f"Would move {len(root_files)} exports, {len(ARCHIVE_DIRS)} directories and the manifest")
        return
    ARCHIVE.mkdir(exist_ok=True)
    for name in sorted(root_files):
        (PROJECT / name).replace(ARCHIVE / name)
    for name in ARCHIVE_DIRS:
        source = PROJECT / name
        if source.exists():
            source.replace(ARCHIVE / name)
    OLD_MANIFEST.replace(MANIFEST)
    print(f"Moved {len(root_files)} exports to {ARCHIVE}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--migrate", action="store_true", help="Move existing exports into 原始导出")
    parser.add_argument("--dry-run", action="store_true", help="Report changes without writing")
    args = parser.parse_args()
    source_root = PROJECT if args.migrate and OLD_MANIFEST.exists() else ARCHIVE
    if args.migrate:
        migrate(dry_run=args.dry_run)
    build_view(source_root if args.dry_run else ARCHIVE, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
