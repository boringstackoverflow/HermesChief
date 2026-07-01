#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

try:
    import yaml
except Exception:
    yaml = None

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "LICENSE",
    "skills/productivity/hermes-chief-daily-task-manager/SKILL.md",
    "skills/productivity/hermes-chief-daily-task-prep/SKILL.md",
    "skills/productivity/hermes-chief-executive-assistant/SKILL.md",
    "skills/productivity/hermes-chief-business-development/SKILL.md",
    "templates/workspace/chief-of-staff/priority-map.md",
    "templates/workspace/chief-of-staff/auto-resolver.md",
    "templates/workspace/chief-of-staff/meeting-notes.md",
    "templates/workspace/chief-of-staff/tasks.md",
    "templates/workspace/chief-of-staff/tasks-completed.md",
    "templates/workspace/chief-of-staff/tools.md",
    "templates/workspace/chief-of-staff/heartbeat.md",
    "templates/workspace/chief-of-staff/memory/meeting-notes-state.json",
    "cron/jobs.template.json",
]

PRIVATE_PATTERNS = [
    r"telegram:" + r"\d{5,}",
    r"/" + r"Users/" + r"[A-Za-z0-9._-]+",
]

errors = []

for rel in REQUIRED:
    if not (ROOT / rel).exists():
        errors.append(f"missing required file: {rel}")

for skill in (ROOT / "skills" / "productivity").glob("hermes-chief-*/SKILL.md"):
    text = skill.read_text(encoding="utf-8")
    if not text.startswith("---"):
        errors.append(f"{skill}: missing opening frontmatter")
        continue
    m = re.search(r"\n---\s*\n", text[3:])
    if not m:
        errors.append(f"{skill}: missing closing frontmatter")
        continue
    fm_text = text[3:m.start() + 3]
    if yaml:
        try:
            fm = yaml.safe_load(fm_text)
        except Exception as e:
            errors.append(f"{skill}: YAML parse error: {e}")
            continue
        if not isinstance(fm, dict):
            errors.append(f"{skill}: frontmatter is not a mapping")
            continue
        for key in ["name", "description"]:
            if not fm.get(key):
                errors.append(f"{skill}: missing {key}")
        if len(fm.get("description", "")) > 1024:
            errors.append(f"{skill}: description > 1024 chars")

# JSON validation
for rel in ["cron/jobs.template.json", "templates/workspace/chief-of-staff/memory/meeting-notes-state.json"]:
    try:
        json.loads((ROOT / rel).read_text(encoding="utf-8"))
    except Exception as e:
        errors.append(f"{rel}: invalid JSON: {e}")

# Private leakage scan
for path in ROOT.rglob("*"):
    if path.is_file() and ".git" not in path.parts:
        text = path.read_text(encoding="utf-8", errors="ignore")
        for pat in PRIVATE_PATTERNS:
            if re.search(pat, text):
                errors.append(f"private/leaky pattern {pat!r} in {path.relative_to(ROOT)}")

if errors:
    print("VALIDATION FAILED")
    for e in errors:
        print("-", e)
    sys.exit(1)

print("VALIDATION OK")
