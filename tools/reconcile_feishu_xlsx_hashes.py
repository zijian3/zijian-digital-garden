"""Reconcile manifest hashes after a verified, dimension-only XLSX repair."""

import argparse
import hashlib
from io import BytesIO
import json
from pathlib import Path
import subprocess
from zipfile import ZipFile

from repair_feishu_xlsx_dimensions import DIMENSION


ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "麦琪的花园项目" / "原始导出"
MANIFEST = PROJECT / ".sync-manifest.json"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def original_bytes(path):
    relative = path.relative_to(ROOT).as_posix()
    result = subprocess.run(["git", "show", f"HEAD:{relative}"], cwd=ROOT,
                            capture_output=True, check=True)
    return result.stdout


def dimension_only(before, after):
    with ZipFile(BytesIO(before)) as old, ZipFile(BytesIO(after)) as new:
        if old.namelist() != new.namelist() or old.testzip() or new.testzip():
            return False, 0
        changed = 0
        for name in old.namelist():
            prior = old.read(name)
            current = new.read(name)
            if prior == current:
                continue
            if not name.startswith("xl/worksheets/sheet") or not name.endswith(".xml"):
                return False, changed
            mask = lambda match: match.group(1) + b"RANGE" + match.group(2)
            if DIMENSION.sub(mask, prior, count=1) != DIMENSION.sub(mask, current, count=1):
                return False, changed
            changed += 1
        return changed > 0, changed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fix", action="store_true")
    args = parser.parse_args()
    raw = MANIFEST.read_bytes().decode("utf-8")
    manifest = json.loads(raw)
    changes = []
    dimensions = 0
    for item in manifest.values():
        if item.get("kind") != "sheet":
            continue
        for name, old_hash in item.get("files", {}).items():
            if not name.endswith(".xlsx"):
                continue
            path = PROJECT / name
            current = path.read_bytes()
            new_hash = digest(current)
            if old_hash == new_hash:
                continue
            original = original_bytes(path)
            if digest(original) != old_hash:
                raise ValueError(f"Manifest does not match Git original: {name}")
            valid, count = dimension_only(original, current)
            if not valid:
                raise ValueError(f"Changes beyond worksheet dimensions: {name}")
            if raw.count(f'"{old_hash}"') != 1:
                raise ValueError(f"Manifest hash is not unique: {name}")
            changes.append((old_hash, new_hash))
            dimensions += count
    if args.fix:
        for old_hash, new_hash in changes:
            raw = raw.replace(f'"{old_hash}"', f'"{new_hash}"')
        if len(json.loads(raw)) != len(manifest):
            raise ValueError("Manifest changed shape")
        MANIFEST.write_bytes(raw.encode("utf-8"))
    print(f"{len(changes)} XLSX hashes {'updated' if args.fix else 'need update'}; {dimensions} worksheet dimensions verified")


if __name__ == "__main__":
    main()
