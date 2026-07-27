#!/usr/bin/env python3
"""Build reproducible .skill ZIP archives from canonical skill folders."""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "dist"
FIXED_TIME = (2020, 1, 1, 0, 0, 0)


def package(folder: Path) -> Path:
    target = OUTPUT / f"{folder.name}.skill"
    files = sorted(
        path for path in folder.rglob("*")
        if path.is_file() and path.suffix != ".skill" and "__pycache__" not in path.parts
    )
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            relative = Path(folder.name) / path.relative_to(folder)
            info = zipfile.ZipInfo(relative.as_posix(), FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())
    return target


def main() -> int:
    names = sys.argv[1:] or [
        "project-understanding",
        "decision-planner",
        "project-execution",
        "diagramming",
        "project-one-slider",
    ]
    OUTPUT.mkdir(exist_ok=True)
    for name in names:
        folder = ROOT / name
        if not (folder / "SKILL.md").is_file():
            print(f"Missing skill: {name}", file=sys.stderr)
            return 1
        print(package(folder).relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
