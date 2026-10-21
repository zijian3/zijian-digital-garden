"""Create searchable Obsidian notes from Feishu XLSX exports without changing them."""

import argparse
import html
import json
from pathlib import Path
import posixpath
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "麦琪的花园项目" / "原始导出"
PREVIEWS = PROJECT / "_表格预览"
SHEET_NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PACKAGE_REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
CELL_REF = re.compile(r"^([A-Z]+)([1-9][0-9]*)$")


def xml_from(archive, name):
    return ET.fromstring(archive.read(name))


def shared_strings(archive):
    if "xl/sharedStrings.xml" not in archive.namelist():
        return []
    root = xml_from(archive, "xl/sharedStrings.xml")
    return ["".join(node.text or "" for node in item.iter(f"{{{SHEET_NS}}}t"))
            for item in root.findall(f"{{{SHEET_NS}}}si")]


def relationships(archive, name):
    if name not in archive.namelist():
        return {}
    return {item.get("Id"): item.get("Target")
            for item in xml_from(archive, name).findall(f"{{{PACKAGE_REL_NS}}}Relationship")}


def sheet_paths(archive):
    rels = relationships(archive, "xl/_rels/workbook.xml.rels")
    root = xml_from(archive, "xl/workbook.xml")
    for sheet in root.findall(f".//{{{SHEET_NS}}}sheet"):
        target = rels[sheet.get(f"{{{REL_NS}}}id")]
        name = target.lstrip("/") if target.startswith("/") else posixpath.normpath(posixpath.join("xl", target))
        yield sheet.get("name"), name


def cell_text(cell, strings):
    kind = cell.get("t")
    value = cell.find(f"{{{SHEET_NS}}}v")
    formula = cell.find(f"{{{SHEET_NS}}}f")
    if kind == "inlineStr":
        text = "".join(part.text or "" for part in cell.iter(f"{{{SHEET_NS}}}t"))
    elif value is None or value.text is None:
        text = ""
    elif kind == "s":
        text = strings[int(value.text)]
    elif kind == "b":
        text = "TRUE" if value.text == "1" else "FALSE"
    else:
        text = value.text
    if not text and formula is not None and formula.text:
        text = "=" + formula.text
    return text


def sheet_hyperlinks(archive, sheet, sheet_path):
    rel_path = posixpath.join(posixpath.dirname(sheet_path), "_rels",
                                  posixpath.basename(sheet_path) + ".rels")
    rels = relationships(archive, rel_path)
    links = {}
    for item in sheet.findall(f".//{{{SHEET_NS}}}hyperlink"):
        reference = item.get("ref")
        target = rels.get(item.get(f"{{{REL_NS}}}id")) or item.get("location")
        if reference and target:
            links[reference] = target
    return links


def markdown_cell(value):
    return html.escape(value, quote=False).replace("|", "\\|").replace("\r\n", "\n").replace("\r", "\n").replace("\n", "<br>")


def render_workbook(path, source_url=""):
    title = path.stem.rsplit("--", 1)[0]
    lines = [f"# {title}", "", f"[打开原始表格](../{path.name})"]
    if source_url:
        lines.append(f"[查看飞书源文件]({source_url})")
    lines.extend(["", "> 此页是导出表格的文字预览。单元格坐标保留；公式、格式与图片以 XLSX 原件为准。", ""])
    total_cells = 0
    with ZipFile(path) as archive:
        if archive.testzip() is not None:
            raise ValueError(f"Damaged XLSX: {path}")
        strings = shared_strings(archive)
        for name, sheet_path in sheet_paths(archive):
            lines.extend([f"## {name}", "", "| 行 | 单元格 | 内容 |", "| ---: | :--- | :--- |"])
            sheet = xml_from(archive, sheet_path)
            hyperlinks = sheet_hyperlinks(archive, sheet, sheet_path)
            cells = 0
            for cell in sheet.findall(f".//{{{SHEET_NS}}}sheetData/{{{SHEET_NS}}}row/{{{SHEET_NS}}}c"):
                reference = cell.get("r", "")
                match = CELL_REF.fullmatch(reference)
                if not match:
                    raise ValueError(f"Invalid cell reference in {path.name}: {reference}")
                value = cell_text(cell, strings)
                if reference in hyperlinks and hyperlinks[reference] not in value:
                    value += f"\n链接：{hyperlinks[reference]}"
                if value.strip():
                    lines.append(f"| {match.group(2)} | {match.group(1)} | {markdown_cell(value)} |")
                    cells += 1
            if not cells:
                lines.append("| - | - | 此工作表没有文字或数值单元格 |")
            total_cells += cells
            lines.append("")
        media_count = sum(item.filename.startswith("xl/media/") and not item.is_dir()
                          for item in archive.infolist())
    if media_count:
        lines.extend([f"原始表格还包含 {media_count} 个图片文件，请在 XLSX 原件中查看位置和格式。", ""])
    return "\n".join(lines), total_cells, media_count


def render_all(check=False):
    manifest = json.loads((PROJECT / ".sync-manifest.json").read_text(encoding="utf-8"))
    sheets = [(PROJECT / name, item["url"])
              for item in manifest.values() if item.get("kind") == "sheet"
              for name in item.get("files", {}) if name.endswith(".xlsx")]
    if not check:
        PREVIEWS.mkdir(exist_ok=True)
    cells = 0
    media = 0
    index = ["# 表格预览", "", "| 文档 | 文字/数值/公式单元格 | 图片 |", "| :--- | ---: | ---: |"]
    for path, url in sorted(sheets):
        preview, cell_count, media_count = render_workbook(path, url)
        target = PREVIEWS / path.with_suffix(".md").name
        if check:
            if not target.exists() or target.read_text(encoding="utf-8") != preview:
                raise ValueError(f"Preview is missing or stale: {target}")
        else:
            target.write_text(preview, encoding="utf-8")
        title = path.stem.rsplit("--", 1)[0].replace("|", "\\|")
        index.append(f"| [[{target.stem}|{title}]] | {cell_count} | {media_count} |")
        cells += cell_count
        media += media_count
    index_text = "\n".join(index) + "\n"
    index_path = PREVIEWS / "索引.md"
    if check:
        if not index_path.exists() or index_path.read_text(encoding="utf-8") != index_text:
            raise ValueError(f"Preview index is missing or stale: {index_path}")
    else:
        index_path.write_text(index_text, encoding="utf-8")
    return len(sheets), cells, media


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify existing previews without writing")
    args = parser.parse_args()
    sheets, cells, media = render_all(check=args.check)
    print(f"{sheets} spreadsheet previews {'checked' if args.check else 'written'}; {cells} populated cells; {media} embedded media files")


if __name__ == "__main__":
    main()
