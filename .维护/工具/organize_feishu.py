"""Build categorized Markdown notes from temporary Feishu exports."""

import hashlib
import html
import json
from pathlib import Path
import re
from zipfile import ZipFile

from render_feishu_spreadsheets import (
    SHEET_NS, cell_text, shared_strings, sheet_hyperlinks, sheet_paths, xml_from,
)


ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / "麦琪的花园项目"
VIEW_MANIFEST = PROJECT / ".reading-view-manifest.json"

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
    # These whiteboards are embedded in their canonical topic notes instead of
    # being maintained as one-image wrapper pages.
    "关卡拆分", "裂隙探测器UI", "内容梳理", "平原地区玩法流程设计",
    "雪原&沙漠地区玩法流程", "终局玩法思考", "流派职业思考", "玩法思考",
    "种植玩法思维导图", "自动化", "自动化机关&谜题房间随想",
    "道具生成系统（画板）", "祭坛系统迭代",
    "预制地图程序填充功能策划案", "预制地图蔓延填充功能策划案",
    # This former wrapper contained no task flow; do not recreate it on sync.
    "任务流程",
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
    body = re.sub(r"(?<=\]\()_assets/", "../_assets/", body)
    return f"# {display}\n\n{body}\n"


def render_sheet(source, display, url):
    lines = [f"# {display}", ""]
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
                    if target and "feishu" not in target and "larksuite" not in target and target not in value:
                        value += f"\n链接：{target}"
                    if value:
                        values.append(html.escape(value, quote=False).replace("\n", "<br>").replace("|", "\\|"))
                        count += 1
                if values:
                    sheet_lines.append("- " + "；".join(values))
            if sheet_lines:
                lines.extend([f"## {sheet_name}", "", *sheet_lines, ""])
    if not count:
        return None
    return "\n".join(lines)


def planned_notes(manifest, source_root):
    notes = {}
    ambiguous_targets = set()
    skipped = {"empty": [], "reference": [], "snapshot": [], "retired": [], "ambiguous": [], "protected": []}
    previous = json.loads(VIEW_MANIFEST.read_text(encoding="utf-8")) if VIEW_MANIFEST.exists() else {}
    for key, item in manifest.items():
        kind = item.get("kind")
        title = item.get("title", "未命名")
        display = NAME_OVERRIDES.get(key[:12], title)
        if kind not in ("docx", "sheet"):
            skipped["snapshot"].append(title)
            continue
        if title in REFERENCE_ONLY or display in REFERENCE_ONLY:
            skipped["reference"].append(title)
            continue
        extension = ".md" if kind == "docx" else ".xlsx"
        sources = [source_root / name for name in item.get("files", {}) if name.endswith(extension)]
        if len(sources) != 1 or not sources[0].exists():
            raise ValueError(f"Missing or ambiguous export for {title}: {sources}")
        category = category_for(title)
        target = Path(category) / (safe_name(display) + ".md")
        # Reuse a note's maintained location after directory organization.
        existing = [path for path in PROJECT.rglob(target.name) if path.is_file()]
        if len(existing) == 1:
            target = existing[0].relative_to(PROJECT)
            if target in notes or target in ambiguous_targets:
                notes.pop(target, None)
                ambiguous_targets.add(target)
                skipped["ambiguous"].append(title)
                skipped["protected"].append(target.as_posix())
                continue
        elif len(existing) > 1:
            skipped["ambiguous"].append(title)
            skipped["protected"].extend(path.relative_to(PROJECT).as_posix() for path in existing)
            continue
        elif target.as_posix() in previous:
            # A previously imported file has been retired or renamed. An import
            # must not silently restore its old path alongside curated content.
            skipped["retired"].append(title)
            continue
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


def build_view(source_root, dry_run=False):
    manifest = json.loads((source_root / ".sync-manifest.json").read_text(encoding="utf-8"))
    notes, skipped = planned_notes(manifest, source_root)
    if dry_run:
        print(f"Would build {len(notes)} reading notes: " + ", ".join(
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
        if name == "README.md":
            continue
        if name in skipped["protected"]:
            current[name] = old_hash
            continue
        if name not in current:
            target = PROJECT / name
            if target.exists() and digest(target.read_bytes()) == old_hash:
                target.unlink()
    VIEW_MANIFEST.write_text(json.dumps(current, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Built {len(notes)} reading notes")






