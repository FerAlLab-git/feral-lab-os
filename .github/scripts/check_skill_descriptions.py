"""Fail if the description of any skill is missing or longer than 1,024 characters.

claude.ai rejects a skill with a longer description. Run from the repository root:
    python3 .github/scripts/check_skill_descriptions.py
Needs PyYAML.
"""

import sys
from pathlib import Path

import yaml

MAX_CHARS = 1024


def read_description(path):
    """Return the description in the YAML frontmatter, or None if there is none."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    end = next((i for i, x in enumerate(lines[1:], 1) if x.strip() == "---"), None)
    if end is None:
        return None
    meta = yaml.safe_load("\n".join(lines[1:end]))
    description = meta.get("description") if isinstance(meta, dict) else None
    return description if isinstance(description, str) and description.strip() else None


def main():
    paths = sorted(Path("plugins").glob("*/skills/*/SKILL.md"))
    if not paths:
        print("No skills found. Run this from the repository root.")
        return 1
    n_failed = 0
    for path in paths:
        description = read_description(path)
        if description is None:
            n_failed += 1
            print(f"FAIL {path}: no description")
        elif len(description) > MAX_CHARS:
            n_failed += 1
            print(f"FAIL {path}: {len(description)} characters (maximum {MAX_CHARS})")
        else:
            print(f"ok   {path}: {len(description)} characters")
    return 1 if n_failed else 0


if __name__ == "__main__":
    sys.exit(main())
