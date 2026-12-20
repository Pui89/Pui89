#!/usr/bin/env python3
"""Validate PUI89 Agent Skills metadata using only the Python standard library."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1] / "skills"
REQUIRED = ("name", "description")


def parse_frontmatter(path: Path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter at file start")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError("unterminated YAML frontmatter")
    metadata = {}
    for line in parts[1].strip().splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = re.fullmatch(r"([a-zA-Z][a-zA-Z0-9_-]*):\s*(.*?)\s*", line)
        if not match:
            raise ValueError(f"unsupported or malformed metadata line: {line!r}")
        key, value = match.groups()
        if key in metadata:
            raise ValueError(f"duplicate metadata key: {key}")
        metadata[key] = value
    return metadata, parts[2].strip()


def main():
    if not ROOT.is_dir():
        print(f"ERROR: skills directory not found: {ROOT}")
        return 2

    skill_files = sorted(ROOT.glob("*/SKILL.md"))
    if not skill_files:
        print("ERROR: no */SKILL.md files found")
        return 2

    errors = []
    names = set()
    for path in skill_files:
        try:
            metadata, body = parse_frontmatter(path)
            for key in REQUIRED:
                if not metadata.get(key):
                    raise ValueError(f"missing required field: {key}")
            name = metadata["name"]
            description = metadata["description"]
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
                raise ValueError(f"invalid skill name: {name!r}")
            if name != path.parent.name:
                raise ValueError(
                    f"name {name!r} does not match directory {path.parent.name!r}"
                )
            if name in names:
                raise ValueError(f"duplicate skill name: {name}")
            names.add(name)
            if len(description) > 1024:
                raise ValueError("description exceeds 1024 characters")
            if not body:
                raise ValueError("skill instructions body is empty")
            print(f"PASS {path.relative_to(ROOT.parent.parent)}")
        except (OSError, UnicodeError, ValueError) as exc:
            errors.append(f"{path}: {exc}")

    if errors:
        for error in errors:
            print(f"FAIL {error}")
        print(f"FAILED: {len(errors)} issue(s) across {len(skill_files)} skill(s)")
        return 1

    print(f"PASS: {len(skill_files)} skill file(s); metadata and structure checks only")
    print("NOTE: this does not validate runtime behavior, safety, licensing, or task quality.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
