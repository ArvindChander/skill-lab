#!/usr/bin/env python3
"""Validate the repository's first-level Agent Skill packages and eval catalog."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
LINK = re.compile(r"\[[^\]]+\]\(([^)]+\.md)\)")
NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_frontmatter(text: str) -> dict[str, str]:
    match = FRONTMATTER.match(text)
    if not match:
        return {}
    values: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip()
    return values


def validate_skill(path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    metadata = parse_frontmatter(text)
    allowed = {"name", "description"}
    extra = set(metadata) - allowed
    name = metadata.get("name", "")
    description = metadata.get("description", "")

    if extra:
        errors.append(f"{path}: unsupported frontmatter keys: {sorted(extra)}")
    if name != path.parent.name:
        errors.append(f"{path}: name {name!r} does not match folder {path.parent.name!r}")
    if not NAME.fullmatch(name):
        errors.append(f"{path}: invalid kebab-case name {name!r}")
    if not description:
        errors.append(f"{path}: description is required")
    if len(description) > 1024:
        errors.append(f"{path}: description exceeds 1024 characters")
    if len(text.splitlines()) > 500:
        errors.append(f"{path}: SKILL.md exceeds 500 lines")
    if "TODO" in text:
        errors.append(f"{path}: unresolved TODO")

    for target in LINK.findall(text):
        if "://" in target or target.startswith("/"):
            continue
        resolved = (path.parent / target).resolve()
        if not resolved.is_file():
            errors.append(f"{path}: missing linked reference {target}")

    agent_yaml = path.parent / "agents" / "openai.yaml"
    if not agent_yaml.is_file():
        errors.append(f"{path.parent}: missing agents/openai.yaml")
    else:
        yaml_text = agent_yaml.read_text(encoding="utf-8")
        for key in ("display_name:", "short_description:", "default_prompt:"):
            if key not in yaml_text:
                errors.append(f"{agent_yaml}: missing {key[:-1]}")
        if f"${name}" not in yaml_text:
            errors.append(f"{agent_yaml}: default prompt must mention ${name}")

    return errors


def validate_evals(skill_names: set[str]) -> list[str]:
    path = ROOT / "evals" / "cases.json"
    errors: list[str] = []
    try:
        cases = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"{path}: {exc}"]

    ids: set[str] = set()
    for case in cases:
        case_id = case.get("id")
        if not case_id or case_id in ids:
            errors.append(f"{path}: missing or duplicate id {case_id!r}")
        ids.add(case_id)
        expected = case.get("expected_skill")
        if expected is not None and expected not in skill_names:
            errors.append(f"{path}: {case_id} refers to unknown skill {expected!r}")
        if not case.get("prompt") or not case.get("expected_mode"):
            errors.append(f"{path}: {case_id} lacks prompt or expected_mode")
    return errors


def main() -> int:
    skill_files = sorted(ROOT.glob("*/SKILL.md"))
    errors: list[str] = []
    skill_names: set[str] = set()
    for path in skill_files:
        metadata = parse_frontmatter(path.read_text(encoding="utf-8"))
        if metadata.get("name"):
            skill_names.add(metadata["name"])
        errors.extend(validate_skill(path))
    errors.extend(validate_evals(skill_names))

    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors))
        return 1
    print(f"Validated {len(skill_files)} skills and eval catalog.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
