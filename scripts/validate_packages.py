#!/usr/bin/env python3
"""Validate packaged skills and confirm their contents match canonical sources."""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"


def source_files(folder: Path) -> dict[str, bytes]:
    return {
        (Path(folder.name) / path.relative_to(folder)).as_posix(): path.read_bytes()
        for path in sorted(folder.rglob("*"))
        if path.is_file() and path.suffix != ".skill" and "__pycache__" not in path.parts
    }


def validate(folder: Path) -> list[str]:
    errors: list[str] = []
    archive_path = DIST / f"{folder.name}.skill"
    if not archive_path.is_file():
        return [f"{archive_path.relative_to(ROOT)}: missing package"]

    expected = source_files(folder)
    try:
        with zipfile.ZipFile(archive_path) as archive:
            corrupt = archive.testzip()
            if corrupt:
                errors.append(f"{archive_path.relative_to(ROOT)}: corrupt member {corrupt}")
            names = set(archive.namelist())
            if names != set(expected):
                missing = sorted(set(expected) - names)
                extra = sorted(names - set(expected))
                errors.append(
                    f"{archive_path.relative_to(ROOT)}: content mismatch; "
                    f"missing={missing}, extra={extra}"
                )
            for name in names & set(expected):
                if archive.read(name) != expected[name]:
                    errors.append(
                        f"{archive_path.relative_to(ROOT)}: stale content for {name}"
                    )
    except zipfile.BadZipFile as exc:
        errors.append(f"{archive_path.relative_to(ROOT)}: {exc}")
    return errors


def main() -> int:
    folders = sorted(path.parent for path in ROOT.glob("*/SKILL.md"))
    errors: list[str] = []
    for folder in folders:
        errors.extend(validate(folder))

    packaged = {path.stem for path in DIST.glob("*.skill")}
    sources = {folder.name for folder in folders}
    for stale in sorted(packaged - sources):
        errors.append(f"dist/{stale}.skill: no matching source skill")

    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors))
        return 1
    print(f"Validated {len(folders)} packaged skills against canonical sources.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
