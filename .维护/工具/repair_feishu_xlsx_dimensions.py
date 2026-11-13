"""Correct worksheet ranges in Feishu-exported XLSX files without changing cells."""

import argparse
from copy import copy
import hashlib
import os
from pathlib import Path
import re
import sys
import tempfile
from zipfile import ZipFile
from xml.etree import ElementTree


NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
CELL = re.compile(r"([A-Z]+)([1-9][0-9]*)$")
DIMENSION = re.compile(rb'(<dimension\b[^>]*\bref=")[^"]*(")')


def cell_position(reference):
    match = CELL.fullmatch(reference.replace("$", ""))
    if not match:
        raise ValueError(f"Unexpected cell reference: {reference}")
    column = 0
    for letter in match.group(1):
        column = column * 26 + ord(letter) - ord("A") + 1
    return column, int(match.group(2))


def column_name(number):
    result = ""
    while number:
        number, remainder = divmod(number - 1, 26)
        result = chr(ord("A") + remainder) + result
    return result


def corrected_sheet(xml):
    root = ElementTree.fromstring(xml)
    dimension = root.find(f"{{{NS}}}dimension")
    if dimension is None:
        raise ValueError("Worksheet has no dimension element")

    positions = []
    for cell in root.iter(f"{{{NS}}}c"):
        if cell.get("r"):
            positions.append(cell_position(cell.get("r")))
    for merged in root.iter(f"{{{NS}}}mergeCell"):
        for endpoint in merged.get("ref", "").split(":"):
            positions.append(cell_position(endpoint))
    if not positions:
        return xml, False

    left = min(column for column, _ in positions)
    right = max(column for column, _ in positions)
    top = min(row for _, row in positions)
    bottom = max(row for _, row in positions)
    reference = f"{column_name(left)}{top}:{column_name(right)}{bottom}"
    if dimension.get("ref") == reference:
        return xml, False

    replacement = rb"\g<1>" + reference.encode("ascii") + rb"\g<2>"
    updated, count = DIMENSION.subn(replacement, xml, count=1)
    if count != 1:
        raise ValueError("Could not update the worksheet dimension")
    return updated, True


def repair(path, fix):
    original_hash = hashlib.sha256(path.read_bytes()).digest()
    with ZipFile(path) as source:
        if source.testzip() is not None:
            raise ValueError("XLSX has a damaged ZIP member")
        entries = source.infolist()
        changes = {}
        for entry in entries:
            name = entry.filename
            if name.startswith("xl/worksheets/sheet") and name.endswith(".xml"):
                updated, changed = corrected_sheet(source.read(name))
                if changed:
                    changes[name] = updated
        if not fix or not changes:
            return len(changes)

        with tempfile.NamedTemporaryFile(dir=path.parent, suffix=".xlsx", delete=False) as temp:
            temporary = Path(temp.name)
        try:
            with ZipFile(temporary, "w") as target:
                for entry in entries:
                    target.writestr(copy(entry), changes.get(entry.filename, source.read(entry.filename)))
            with ZipFile(temporary) as check:
                if check.testzip() is not None:
                    raise ValueError("Repaired XLSX has a damaged ZIP member")
                if check.namelist() != source.namelist():
                    raise ValueError("Repaired XLSX changed the ZIP member list")
                for entry in entries:
                    if entry.filename not in changes and check.read(entry.filename) != source.read(entry.filename):
                        raise ValueError(f"Unexpected change in {entry.filename}")
        except BaseException:
            temporary.unlink(missing_ok=True)
            raise

    if hashlib.sha256(path.read_bytes()).digest() != original_hash:
        temporary.unlink(missing_ok=True)
        raise RuntimeError(f"Source changed during repair: {path}")
    os.replace(temporary, path)
    return len(changes)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--fix", action="store_true")
    args = parser.parse_args()
    files = sorted(args.directory.glob("*.xlsx"))
    sheets = 0
    for path in files:
        changed = repair(path, args.fix)
        sheets += changed
        status = "FIXED" if args.fix and changed else "NEEDS FIX" if changed else "OK"
        print(f"{status} {path.name}: {changed} sheets")
    print(f"{len(files)} workbooks checked; {sheets} worksheet dimensions {'fixed' if args.fix else 'need repair'}")


if __name__ == "__main__":
    main()
