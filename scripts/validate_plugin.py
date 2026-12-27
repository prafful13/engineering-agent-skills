#!/usr/bin/env python3
"""Validate plugin.json, all skills/*/SKILL.md frontmatter, and zero-PII/secrets hygiene."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FORBIDDEN_PATTERNS = [
    (re.compile(r"/Users/[a-zA-Z0-9._-]+/"), "hardcoded macOS user path"),
    (re.compile(r"ghp_[A-Za-z0-9]{20,}"), "GitHub classic PAT"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "AWS access key ID"),
    (re.compile(r"-----BEGIN [A-Z ]+PRIVATE KEY-----"), "private key block"),
    (re.compile(r"[a-zA-Z0-9._%+-]+@gmail\.com"), "personal Gmail address"),
]


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}
    meta: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        meta[k.strip().lower()] = v.strip().strip("'\"")
    return meta


def validate_repo(root: Path = ROOT) -> list[str]:
    errors: list[str] = []

    plugin_path = root / "plugin.json"
    if not plugin_path.exists():
        errors.append("Missing plugin.json")
    else:
        try:
            pj = json.loads(plugin_path.read_text(encoding="utf-8"))
            for field in ("name", "displayName", "description", "version", "author"):
                if not pj.get(field):
                    errors.append(f"plugin.json missing required field: {field}")
        except Exception as exc:
            errors.append(f"Invalid plugin.json: {exc}")

    skills_dir = root / "skills"
    skill_files = sorted(skills_dir.glob("*/SKILL.md")) if skills_dir.exists() else []
    if not skill_files:
        errors.append("No skills/*/SKILL.md files found")

    for sf in skill_files:
        slug = sf.parent.name
        text = sf.read_text(encoding="utf-8")
        meta = parse_frontmatter(text)
        if not meta.get("name"):
            errors.append(f"{sf.relative_to(root)}: missing frontmatter 'name'")
        elif meta["name"] != slug:
            errors.append(f"{sf.relative_to(root)}: frontmatter name {meta['name']!r} != dir {slug!r}")
        if not meta.get("description"):
            errors.append(f"{sf.relative_to(root)}: missing frontmatter 'description'")

    # Scan all tracked text files for PII/secrets (skip validator itself)
    self_path = (root / "scripts" / "validate_plugin.py").resolve()
    test_path = (root / "tests" / "test_plugin.py").resolve()
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        if ".git" in p.parts or "__pycache__" in p.parts:
            continue
        if p.resolve() in (self_path, test_path):
            continue
        if p.suffix.lower() not in {".md", ".json", ".yml", ".yaml", ".py", ".txt"}:
            continue
        content = p.read_text(encoding="utf-8", errors="ignore")
        for rx, label in FORBIDDEN_PATTERNS:
            if rx.search(content):
                errors.append(f"{p.relative_to(root)}: matched forbidden pattern ({label})")

    return errors


def main() -> int:
    errors = validate_repo(ROOT)
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    count = len(list((ROOT / "skills").glob("*/SKILL.md")))
    print(f"OK: plugin.json valid, {count} skills validated, 0 PII/secret findings.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
