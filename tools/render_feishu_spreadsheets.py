"""Read cells and links from temporary Feishu XLSX exports."""

import posixpath
from xml.etree import ElementTree as ET


SHEET_NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PACKAGE_REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"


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
