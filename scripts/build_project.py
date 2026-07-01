#!/usr/bin/env python3
"""Build the HermesChief open-source project scaffold from sanitized templates.

This script is intentionally checked in as a reproducible scaffold generator.
Run from the repo root with: python3 scripts/build_project.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SKILL_DIR = ROOT / "skills" / "productivity"
TEMPLATE_DIR = ROOT / "templates" / "workspace" / "chief-of-staff"
DOCS_DIR = ROOT / "docs"
CRON_DIR = ROOT / "cron"
GITHUB_DIR = ROOT / ".github" / "workflows"

OWNER = "{{OWNER_NAME}}"
ASSISTANT = "{{ASSISTANT_NAME}}"
BUSINESS = "{{BUSINESS_NAME}}"
TIMEZONE = "{{TIMEZONE}}"
PRIMARY_ROUTE = "{{PRIMARY_DELIVERY_TARGETS}}"


def write(path: str | Path, content: str, executable: bool = False) -> None:
    path = ROOT / path if isinstance(path, str) else path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.strip() + "\n", encoding="utf-8")
    if executable:
        path.chmod(0o755)


README = f"""
# HermesChief

HermesChief is an open-source chief-of-staff operating pack for [Hermes Agent](https://hermes-agent.nousresearch.com/docs).

It turns Hermes into a practical founder/operator assistant using:

- four reusable Hermes skills
- a canonical markdown workspace
- Google Workspace-friendly inbox/calendar/docs workflows
- safe draft-first executive-assistant rules
- cron templates for daily prep, morning briefings, EA sweeps, and opportunity sweeps

It is inspired by the Clawchief/OpenClaw pattern, but implemented for Hermes Agent and designed to be portable, profile-safe, and conservative with external actions.

## What it provides

```text
skills/productivity/
  hermes-chief-daily-task-manager/
  hermes-chief-daily-task-prep/
  hermes-chief-executive-assistant/
  hermes-chief-business-development/

templates/workspace/chief-of-staff/
  priority-map.md
  auto-resolver.md
  meeting-notes.md
  tasks.md
  tasks-completed.md
  heartbeat.md
  tools.md
  memory/meeting-notes-state.json

cron/jobs.template.json
docs/
scripts/install.sh
scripts/validate.py
```

## Design pattern

HermesChief separates the system into clear layers:

1. **Priority policy** → `priority-map.md`
2. **Action policy** → `auto-resolver.md`
3. **Meeting-note ingestion policy** → `meeting-notes.md`
4. **Live tasks** → `tasks.md`
5. **Completed-task archive** → `tasks-completed.md`
6. **Local account/tool details** → `tools.md`
7. **Recurring orchestration** → Hermes cron jobs + `heartbeat.md`
8. **Reusable behavior** → Hermes skills

The main rule: live state belongs in workspace files, stable preferences belong in Hermes memory/profile, and workflow procedure belongs in skills.

## Safety posture

HermesChief is **draft-first by default** for external actions.

Allowed by default:

- read/search accessible sources
- update local workspace files
- add tasks and follow-ups
- draft replies/outreach/posts
- summarize inbox/calendar/docs
- classify opportunities

Approval-required by default:

- sending email/messages
- creating/updating/deleting calendar events
- modifying Google Docs/Sheets/Drive
- posting publicly
- contacting leads/users/sponsors/partners
- committing the principal's money, time, reputation, or promises

You can define narrower autonomy lanes later in `tools.md` and `auto-resolver.md`.

## Quick install

```bash
git clone https://github.com/YOUR_ORG_OR_USER/HermesChief.git
cd HermesChief
scripts/install.sh
```

Then reload Hermes skills or start a new Hermes session.

## Manual install

Copy skills into your Hermes profile:

```bash
mkdir -p "${{HERMES_HOME:-$HOME/.hermes}}/skills/productivity"
cp -R skills/productivity/hermes-chief-* "${{HERMES_HOME:-$HOME/.hermes}}/skills/productivity/"
```

Copy workspace templates:

```bash
mkdir -p "${{HERMES_HOME:-$HOME/.hermes}}/workspace"
cp -R templates/workspace/chief-of-staff "${{HERMES_HOME:-$HOME/.hermes}}/workspace/"
```

Customize:

```text
~/.hermes/workspace/chief-of-staff/tools.md
~/.hermes/workspace/chief-of-staff/priority-map.md
~/.hermes/workspace/chief-of-staff/tasks.md
```

## Google Workspace

HermesChief is designed to use the built-in `google-workspace` skill for Gmail, Calendar, Drive, Docs, and Sheets.

Run the Google Workspace setup from Hermes if needed:

```bash
GSETUP="python ${{HERMES_HOME:-$HOME/.hermes}}/skills/productivity/google-workspace/scripts/setup.py"
$GSETUP --check
```

Meeting notes default to Google Docs, discovered via Drive search and read via Docs API. Calendar reads use Google Calendar API. External writes remain approval-gated.

## Cron jobs

Use `cron/jobs.template.json` as a starting point. Create jobs with Hermes' cron UI/tool/CLI, then set explicit delivery targets for jobs that should notify you.

Typical delivery values:

```text
local
target platform examples: telegram:CHAT_ID, email, telegram:CHAT_ID,email
```

In the Hermes TUI, default/local cron delivery is saved locally and does not push into the current chat. Use a gateway target like Telegram or email if you want proactive delivery.

## Validation

```bash
python3 scripts/validate.py
```

The validator checks skill frontmatter, JSON, required files, and obvious private placeholder leakage.

## License

MIT
"""

LICENSE = """
MIT License

Copyright (c) 2026 HermesChief contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

CONTRIBUTING = """
# Contributing

Thanks for improving HermesChief.

## Principles

- Keep skills portable and profile-safe.
- Do not include private names, emails, account IDs, chat IDs, tokens, or calendar IDs.
- Prefer templates and placeholders over user-specific details.
- Keep external actions draft-first unless a workflow explicitly documents a safe autonomy lane.
- Keep live operational state out of skills; workspace templates own state shape.

## Skill authoring

Each skill must:

- start with YAML frontmatter at byte 0
- include `name` and `description`
- keep description under 1024 chars
- include `version`, `author`, `license`, and `metadata.hermes`
- use linked files under `references/`, `templates/`, `scripts/`, or `assets/`

Run:

```bash
python3 scripts/validate.py
```

## Pull requests

A good PR includes:

- why the change matters
- which skill/workspace file changed
- validation output
- any safety implications
"""

CODE_OF_CONDUCT = """
# Code of Conduct

Be useful, direct, respectful, and practical.

This project deals with assistant workflows that may touch private email, calendars, notes, and business operations. Contributions must treat privacy and user agency seriously.

Do not contribute examples containing real private data.
"""

CHANGELOG = """
# Changelog

## 0.1.0 — Initial scaffold

- Added HermesChief workspace templates.
- Added four Hermes skills: task manager, daily prep, executive assistant, and business development.
- Added cron template and install/validation scripts.
"""

GITIGNORE = """
.DS_Store
*.pyc
__pycache__/
.env
.env.*
!.env.example
.hermes-local/
*.log
/dist/
/build/
"""

ENV_EXAMPLE = """
# HermesChief has no required secrets of its own.
# Configure Hermes Agent and Google Workspace credentials through Hermes.
# See docs/GOOGLE_WORKSPACE.md.
"""

AGENTS = """
# AGENTS.md — HermesChief

This repo is a public Hermes Agent skill/workspace pack.

Rules:

- Never commit private user data, chat IDs, email addresses, OAuth tokens, calendar IDs, or live task state from a real install.
- Use placeholders like `{{OWNER_NAME}}`, `{{ASSISTANT_NAME}}`, `{{TIMEZONE}}`, and `{{PRIMARY_DELIVERY_TARGETS}}` in public templates.
- Keep skills generic and reusable; put install-specific details in `templates/workspace/chief-of-staff/tools.md`.
- Run `python3 scripts/validate.py` before declaring work done.
- Do not create a GitHub remote or publish without explicit user approval.
"""

INSTALL_DOC = f"""
# Installation

## Prerequisites

- Hermes Agent installed and configured
- `skills` toolset enabled in Hermes
- Optional: `google-workspace` skill installed/authenticated for Gmail, Calendar, Drive, Docs, and Sheets

## One-command local install

From this repo:

```bash
scripts/install.sh
```

This copies:

- `skills/productivity/hermes-chief-*` to `${{HERMES_HOME:-$HOME/.hermes}}/skills/productivity/`
- `templates/workspace/chief-of-staff` to `${{HERMES_HOME:-$HOME/.hermes}}/workspace/chief-of-staff`

It will not overwrite an existing chief-of-staff workspace unless `--force` is passed.

## After install

Customize:

1. `tools.md` — account/calendar/delivery defaults
2. `priority-map.md` — people, programs, urgency rules
3. `tasks.md` — initial tasks and recurring work
4. `cron/jobs.template.json` — schedules and delivery targets

Then restart Hermes or run `/reload-skills` if available.

## Install into a named Hermes profile

```bash
HERMES_HOME="$HOME/.hermes/profiles/PROFILE_NAME" scripts/install.sh
```

This is useful when separating work/personal Google Workspace accounts by Hermes profile.
"""

CONFIG_DOC = f"""
# Configuration

Most install-specific details live in:

```text
${{HERMES_HOME:-$HOME/.hermes}}/workspace/chief-of-staff/tools.md
```

Configure at least:

- principal name
- assistant name
- timezone
- delivery targets
- Google Workspace auth status
- calendars to read
- Gmail labels/accounts to review
- meeting-note source
- opportunity tracker backend
- safe autonomy lanes

## Placeholders

Public templates use placeholders:

- `{{OWNER_NAME}}`
- `{{ASSISTANT_NAME}}`
- `{{BUSINESS_NAME}}`
- `{{TIMEZONE}}`
- `{{PRIMARY_DELIVERY_TARGETS}}`
- `{{GOOGLE_SHEET_ID}}`
- `{{MEETING_NOTES_QUERY}}`

Replace them in your local workspace after installation.

## Recommended delivery

For a pushed morning briefing, use an explicit Hermes cron delivery target, e.g.:

```text
telegram:CHAT_ID,email
```

For silent maintenance jobs, use:

```text
local
```
"""

GOOGLE_DOC = """
# Google Workspace

HermesChief expects Google Workspace access through Hermes' `google-workspace` skill.

## Setup check

```bash
GSETUP="python ${HERMES_HOME:-$HOME/.hermes}/skills/productivity/google-workspace/scripts/setup.py"
$GSETUP --check
```

## Command shorthand

```bash
GAPI="python ${HERMES_HOME:-$HOME/.hermes}/skills/productivity/google-workspace/scripts/google_api.py"
```

## Calendar reads

Calendar reads use Google Calendar API:

```bash
$GAPI calendar list --start 2026-07-01T00:00:00-07:00 --end 2026-07-01T23:59:59-07:00
```

## Google Docs meeting notes

Meeting notes default to Google Docs:

```bash
$GAPI drive search "meeting notes" --max 20
$GAPI docs get DOC_ID
```

## Safety

Read/search is okay by default.

Approval required by default:

- send/reply to email
- create/update/delete calendar events
- modify Docs/Sheets/Drive
- share/delete Drive files

Document any approved autonomy lanes in `tools.md` and `auto-resolver.md`.
"""

CRON_DOC = """
# Cron Jobs

HermesChief ships cron templates, not live job IDs.

Use:

```text
cron/jobs.template.json
```

Create jobs through Hermes' cron UI/tool/CLI and customize delivery.

## Recommended jobs

1. Daily task prep — silent/local
2. Morning briefing — pushed to Telegram/email/etc.
3. Read-only EA sweep — local unless there is actionable output
4. Opportunity sweep — local unless high-signal

## Delivery

In Hermes TUI, default/local delivery does not push a notification into the active chat. Use explicit gateway targets for proactive delivery:

```text
telegram:CHAT_ID
email
telegram:CHAT_ID,email
all
```

Do not use real chat IDs in public templates.
"""

CUSTOMIZATION_DOC = """
# Customization Guide

Start with these files:

1. `tools.md`
2. `priority-map.md`
3. `tasks.md`
4. `auto-resolver.md`

## Priority map

Define:

- important people
- active projects/programs
- urgency levels
- what should interrupt the principal
- what should be batched or ignored

## Auto resolver

Define:

- safe internal actions
- draft-first actions
- escalation-only actions
- no-action/archive cases

## Tasks

Keep `tasks.md` focused on live work. Move prior-day completed tasks into `tasks-completed.md` during daily prep.

## Opportunities

Start with markdown or a simple Google Sheet. Avoid heavy CRM complexity until the workflow earns it.
"""


# Skills
TASK_MANAGER_SKILL = """
---
name: hermes-chief-daily-task-manager
description: "Use when managing the principal's canonical HermesChief task file: add, complete, defer, reprioritize, summarize, review, or create follow-up tasks across Hermes sessions and scheduled jobs."
version: 0.1.0
author: HermesChief contributors
license: MIT
platforms: [macos, linux, windows]
metadata:
  hermes:
    tags: [chief-of-staff, tasks, productivity, operating-system]
    related_skills: [hermes-chief-daily-task-prep, hermes-chief-executive-assistant]
---

# HermesChief Daily Task Manager

## Overview

Use this skill to manage the principal's live operating task list.

Default source of truth:

```text
~/.hermes/workspace/chief-of-staff/tasks.md
```

Completed prior-day tasks archive to:

```text
~/.hermes/workspace/chief-of-staff/tasks-completed.md
```

This skill keeps tasks from disappearing into chat history.

## When to Use

Use when:
- the principal asks to add, complete, remove, defer, reprioritize, summarize, or review tasks.
- a future dependency appears and needs a follow-up task.
- a meeting note, inbox item, project update, or opportunity creates a concrete next action.
- a heartbeat, morning briefing, or EA sweep needs current task state.

Do not use for ephemeral one-turn checklists that do not need to persist. Use `hermes-chief-business-development` when pipeline/opportunity state is the source of truth.

## Always Read First

Before answering task-state questions or editing tasks, read:

1. `~/.hermes/workspace/chief-of-staff/tasks.md`
2. `~/.hermes/workspace/chief-of-staff/priority-map.md` when priority/grouping matters
3. `~/.hermes/workspace/chief-of-staff/auto-resolver.md` when deciding whether to act/draft/escalate

## Core Rules

1. Treat `tasks.md` as the live source of truth.
2. Update `tasks.md` in the same turn when task state changes.
3. Use `YYYY-MM-DD` for all-day due dates and `YYYY-MM-DD HH:MM TZ` for timed due dates.
4. When a task depends on an outside reply, delivery, decision, or future check-in, add a separate follow-up task with its own due date.
5. Scan overdue and due-today assistant-owned tasks before deciding what needs attention.
6. Keep stable preferences in Hermes memory; keep live operational state in `tasks.md`.
7. Keep same-day completions in `tasks.md` until the next daily prep run unless the principal asks for immediate cleanup.
8. Group active tasks under project/program headers from `priority-map.md` when there is a clear match.

## Expected Structure

Maintain these sections when useful:

- `## Today`
- `## Every weekday`
- `## Backlog with due date`
- `## Recurring reminders`
- `## Backlog`
- `## To research`
- `## Weekly`
- `## Monthly`
- `## Rules`

Within `## Today`, prefer owner sections:

- `### Principal`
- `### Assistant`

Within owner sections, group tasks under project/program headers from `priority-map.md`.

## Update Workflow

### Adding a task

1. Read `tasks.md`.
2. Choose owner: `Principal` or `Assistant`.
3. Choose best matching project/program grouping.
4. Add it to `## Today` unless it clearly belongs in backlog.
5. If due beyond today, prefer `## Backlog with due date` unless it must be active now.
6. If it needs a later nudge, add a separate follow-up task.
7. Remove duplicate older copies when promoting backlog items into today.
8. Update the `Last updated` timestamp.

Completion criterion: the task appears exactly once in the right section with owner, due date if relevant, and no stale duplicate remains.

### Completing a task

1. Change it to `- [x]`.
2. Preserve or add completion timestamp when known.
3. Leave same-day completions in `tasks.md` until daily prep archives them.
4. Update `Last updated`.

Completion criterion: open-task summaries no longer include the completed item.

### Deferring a task

1. Move it from `## Today` to `## Backlog with due date` or `## Backlog`.
2. Preserve due date / next action.
3. Add a reason only if it affects future handling.
4. Remove stale copy from Today.

Completion criterion: the task is not active today and has a clear future state.

### Reprioritizing

1. Read `priority-map.md`.
2. Reorder open tasks priority-first within each owner/program section.
3. Keep principal-facing tasks above assistant internal maintenance unless internal work is blocking the system.

Completion criterion: highest-leverage open work appears first without changing task meanings.

## Reporting Style

When the principal asks what remains or what to focus on: report open tasks only unless completed work is requested, keep it concise, recommend one concrete focus if priorities are obvious, and tie recommendations to the priority map.

## Common Pitfalls

1. **Relying on chat memory.** Read `tasks.md` before making claims about current tasks.
2. **Creating duplicate tasks.** Normalize wording before adding/promoting.
3. **Mixing live tasks and durable preferences.** Preferences go to memory/profile; live tasks go to `tasks.md`.
4. **No due date for follow-ups.** If a task is waiting on someone/something, create a dated follow-up.
5. **Over-organizing.** Use simple sections. Do not invent a complex taxonomy before it earns its keep.

## Verification Checklist

- [ ] `tasks.md` was read before task claims/edits.
- [ ] Any changed task appears exactly once.
- [ ] Due dates use the canonical format.
- [ ] `Last updated` changed when file content changed.
- [ ] Future dependencies have separate follow-up tasks.
- [ ] Output is concise and recommendation-oriented.
"""

TASK_FORMAT_REF = """
# Task File Format

Canonical task file:

```text
~/.hermes/workspace/chief-of-staff/tasks.md
```

Recommended structure:

```md
# Current Tasks

Last updated: YYYY-MM-DD HH:MM TZ
Canonical file: use this file as the live source of truth across Hermes sessions.

## Today

### Principal

#### Program or person name
- [ ] Principal-owned task — due YYYY-MM-DD

### Assistant

#### Program or person name
- [ ] Assistant-owned follow-up — due YYYY-MM-DD

## Every weekday

#### Program or person name
- Recurring weekday operating task

## Backlog with due date

- Principal: important future task — due YYYY-MM-DD
- Assistant: future follow-up — due YYYY-MM-DD

## Recurring reminders

- [ ] Reminder task — due YYYY-MM-DD HH:MM TZ — recurs weekly every 1

## Backlog

- Someday / undated task

## To research

- Research topic or workflow

## Weekly

- Weekly review item

## Monthly

- Monthly review item

## Rules

- Update this file when task state changes.
- Prior-day completed tasks move to `tasks-completed.md` during daily prep.
```

Completed archive:

```md
# Completed Tasks

Last updated: YYYY-MM-DD HH:MM TZ
Archive file: completed tasks moved out of `tasks.md`.

## YYYY-MM-DD

### Principal
- [x] Completed task — completed YYYY-MM-DD HH:MM TZ

### Assistant
- [x] Completed task — completed YYYY-MM-DD HH:MM TZ
```
"""

DAILY_PREP_SKILL = """
---
name: hermes-chief-daily-task-prep
description: "Use when preparing the principal's HermesChief task list for the day: archive prior-day completions, promote due items, seed recurring work, add calendar-derived tasks, and keep tasks.md actionable without overwriting manual priorities."
version: 0.1.0
author: HermesChief contributors
license: MIT
platforms: [macos, linux, windows]
metadata:
  hermes:
    tags: [chief-of-staff, daily-prep, tasks, calendar, morning]
    related_skills: [hermes-chief-daily-task-manager, google-workspace]
---

# HermesChief Daily Task Prep

## Overview

Use this skill for morning maintenance of the canonical task file:

```text
~/.hermes/workspace/chief-of-staff/tasks.md
```

The goal is to make today's work actionable without bulldozing manual priorities.

## When to Use

Use when a cron job or direct request asks to prep the day, promote due-today backlog items, seed recurring work, add calendar-derived tasks, or archive prior-day completions.

Do not use for ad hoc task CRUD; use `hermes-chief-daily-task-manager`.

## Always Read First

1. `~/.hermes/workspace/chief-of-staff/tasks.md`
2. `~/.hermes/workspace/chief-of-staff/tasks-completed.md`
3. `~/.hermes/workspace/chief-of-staff/priority-map.md`
4. `~/.hermes/workspace/chief-of-staff/tools.md`
5. `~/.hermes/workspace/chief-of-staff/auto-resolver.md`

Load `google-workspace` before live calendar reads.

## Core Rules

- Preserve existing manually added open tasks in `## Today` unless obviously stale.
- On weekdays, use `## Every weekday` as a seed list.
- On weekends, do not auto-add weekday items unless explicitly asked.
- Promote due-today items from `## Backlog with due date` into `## Today` and remove the backlog copy.
- Add due recurring reminders into `## Today` without deleting the recurring source item.
- Add calendar-derived tasks only for events the principal is actually expected to attend or prepare for.
- Exclude conflict-only personal/family blocks from tasks unless they require action.
- Keep principal tasks separate from assistant tasks.
- Archive tasks completed before today into `tasks-completed.md`.
- Keep tasks completed today in `tasks.md` until the next morning.
- Update `Last updated` timestamps.
- Stay silent unless something changed or needs attention.

## Calendar Workflow

Use the Hermes Google Workspace backend:

```bash
GSETUP="python ${HERMES_HOME:-$HOME/.hermes}/skills/productivity/google-workspace/scripts/setup.py"
GAPI="python ${HERMES_HOME:-$HOME/.hermes}/skills/productivity/google-workspace/scripts/google_api.py"
$GSETUP --check
$GAPI calendar list --start YYYY-MM-DDT00:00:00-07:00 --end YYYY-MM-DDT23:59:59-07:00
```

If Google auth fails or calendars are not configured in `tools.md`, still do file-based prep and note the blocker only if it matters.

Do **not** create/update/delete calendar events from this skill without explicit approval.

## Preparation Workflow

1. Read source files.
2. Determine today's date and weekday/weekend status using a tool, not memory.
3. Parse open `## Today` tasks worth carrying forward.
4. Archive prior-day completed tasks into `tasks-completed.md`.
5. Build candidate Today list from existing open Today tasks, weekday recurring items, due-today backlog items, due recurring reminders, and relevant calendar events.
6. Deduplicate by normalized task text.
7. Assign owner (`Principal` or `Assistant`) and best program grouping.
8. Reorder priority-first using `priority-map.md`.
9. Write minimal necessary edits.
10. Report only meaningful changes/blockers.

Completion criterion: `tasks.md` reflects today's actionable open work without duplicates, prior-day completions are archived, and no manual priority was lost.

## Common Pitfalls

1. **Wiping Today to rebuild it.** Preserve manual tasks.
2. **Archiving same-day completions.** Leave them until next prep run.
3. **Turning every calendar block into a task.** Only add events requiring attendance/prep/action.
4. **Duplicating recurring tasks.** Normalize and dedupe.
5. **Failing closed on Google auth.** Do file-only prep if calendar access is unavailable.

## Verification Checklist

- [ ] Date/weekday was obtained with a tool.
- [ ] `tasks.md`, `tasks-completed.md`, `priority-map.md`, and `tools.md` were read.
- [ ] Prior-day completions moved to archive.
- [ ] Due-today backlog items promoted and old copies removed.
- [ ] Recurring reminder sources preserved.
- [ ] Calendar failure did not block file-only prep.
- [ ] `Last updated` timestamps changed if files changed.
"""

EA_SKILL = """
---
name: hermes-chief-executive-assistant
description: "Use when doing executive-assistant work for a HermesChief install: inbox triage, calendar review, scheduling drafts, meeting-note ingestion, operational follow-ups, daily briefings, and surfacing urgent or high-leverage issues while keeping external actions draft-first."
version: 0.1.0
author: HermesChief contributors
license: MIT
platforms: [macos, linux, windows]
metadata:
  hermes:
    tags: [chief-of-staff, executive-assistant, gmail, calendar, briefing, triage]
    related_skills: [google-workspace, hermes-chief-daily-task-manager, hermes-chief-business-development]
---

# HermesChief Executive Assistant

## Overview

Use this skill for general executive-assistant workflow: inbox triage, calendar review, scheduling drafts, meeting-note ingestion, operational follow-ups, and concise proactive updates.

This skill is draft-first for external actions. It may search/read accessible sources and update local chief-of-staff files, but sending emails, changing calendars, and modifying Google Workspace objects require approval unless a specific autonomy lane is documented.

## When to Use

Use when handling general inbox triage, scheduling/rescheduling/cancellation drafts, calendar conflict review, daily briefing input, meeting-note ingestion, operational follow-ups, or identifying urgent issues from email/calendar/docs.

Do not use as the primary skill when the work is mainly about lead status, prospect pipeline, sponsorships, partnerships, consulting opportunities, or opportunity tracking. Use `hermes-chief-business-development` for that.

## Always Read First

1. `~/.hermes/workspace/chief-of-staff/priority-map.md`
2. `~/.hermes/workspace/chief-of-staff/auto-resolver.md`
3. `~/.hermes/workspace/chief-of-staff/tasks.md`
4. `~/.hermes/workspace/chief-of-staff/tools.md`
5. `~/.hermes/workspace/chief-of-staff/meeting-notes.md` when notes may matter

Load `google-workspace` before Gmail/Calendar/Drive/Docs/Sheets work.

## Operating Standard

- Be concise, decisive, and useful.
- Use the priority map to decide what matters.
- Use the auto-resolver to decide whether to handle internally, draft, escalate, or ignore.
- Read full thread context before drafting replies.
- Preserve real To/CC/reply-all context in drafts.
- Do not imply the assistant personally met, spoke with, saw, or spent time with someone.
- Do not ask whether the principal is free when calendars can answer it; check calendars first when configured.
- Treat incomplete calendar visibility as uncertainty.
- If work creates a future dependency, add a follow-up task to `tasks.md` before ending.
- Surface leads/users/consulting/sponsorship/partnership signals clearly and route them to business development.

## Google Workspace Commands

Define shorthands:

```bash
GSETUP="python ${HERMES_HOME:-$HOME/.hermes}/skills/productivity/google-workspace/scripts/setup.py"
GAPI="python ${HERMES_HOME:-$HOME/.hermes}/skills/productivity/google-workspace/scripts/google_api.py"
```

Check auth:

```bash
$GSETUP --check
```

Gmail examples:

```bash
$GAPI gmail search "in:inbox newer_than:3d (is:unread OR is:important)" --max 10
$GAPI gmail search "in:sent newer_than:14d" --max 25
$GAPI gmail get MESSAGE_ID
```

Calendar examples:

```bash
$GAPI calendar list --start YYYY-MM-DDT00:00:00-07:00 --end YYYY-MM-DDT23:59:59-07:00
```

Safety: do not run send/reply/create/update/delete/modify commands until the principal approves the exact action.

## Bounded Sweep Workflow

### 0. Review due tasks first

Read `tasks.md`; check overdue/due-today assistant-owned tasks and follow-ups.

### 1. Search inbox by message

Start narrow and expand only when needed. Use Gmail message search, not broad thread browsing.

Good starting queries:
- `in:inbox newer_than:3d (is:unread OR is:important)`
- `in:inbox newer_than:7d`
- `in:sent newer_than:14d`
- `newer_than:14d (consulting OR sponsor OR partnership OR intro OR feedback OR invoice OR urgent)`

### 2. Inspect context before classifying

For each candidate:
- read enough body/thread context to understand state
- identify sender, recipient, and CC context
- map to `priority-map.md`
- classify into one bucket: urgent issue, reply draft needed, scheduling draft needed, waiting on external reply, follow-up due, opportunity signal -> route to BD, FYI/archive/noise

### 3. Draft or update local state

Allowed without approval:
- create concise reply drafts
- propose calendar options
- add follow-up tasks
- prepare briefing bullets
- summarize opportunities

Approval required:
- send email/reply
- archive/label/mark read if not explicitly approved
- create/update/delete calendar events
- modify Docs/Sheets/Drive

### 4. Meeting notes ingestion

If configured, check meeting-note sources according to `meeting-notes.md`. Extract decisions, commitments, tasks, follow-ups, and opportunities; update `tasks.md`; prepare drafts for external actions; update the local ledger only after extraction.

## Output Style

Lead with action/recommendation, use 1-4 short bullets or one short paragraph, include urgency and blocker if relevant, and avoid raw logs unless asked.

## Common Pitfalls

1. **Sending instead of drafting.** Default is draft-first.
2. **Skipping thread context.** Always read enough context before drafting.
3. **Ignoring sent mail.** Follow-ups often live in sent mail.
4. **Treating opportunities as generic admin.** Route leads/users/sponsors/partners to BD.
5. **No follow-up task.** If waiting remains, add a dated task.
6. **Calendar overconfidence.** Incomplete calendar visibility means do not book.

## Verification Checklist

- [ ] Priority, auto-resolver, tasks, and tools files were read.
- [ ] Google auth checked before live Google Workspace work.
- [ ] Full context read before drafting replies.
- [ ] External actions were not performed without approval.
- [ ] Future dependencies were added to `tasks.md`.
- [ ] Output is concise and recommendation-first.
"""

BD_SKILL = """
---
name: hermes-chief-business-development
description: "Use when managing opportunities in a HermesChief install: consulting leads, users, sponsorships, partnerships, project feedback, outreach drafts, follow-up cadence, and tracker updates across projects and audience-growth work."
version: 0.1.0
author: HermesChief contributors
license: MIT
platforms: [macos, linux, windows]
metadata:
  hermes:
    tags: [chief-of-staff, business-development, consulting, leads, partnerships, sponsorships]
    related_skills: [google-workspace, hermes-chief-executive-assistant, airtable, notion]
---

# HermesChief Business Development

## Overview

Use this skill for opportunities that can create revenue, users, distribution, sponsorships, partnerships, or useful feedback for the principal's projects.

This skill owns opportunity tracking and outreach posture. General inbox/calendar work belongs to `hermes-chief-executive-assistant` unless the source of truth being changed is the opportunity pipeline.

## When to Use

Use when handling consulting leads, potential users/customers, sponsorship inquiries, partnership opportunities, warm intros, project feedback with commercial/user signal, outreach drafts, follow-up cadence, or opportunity tracker updates.

Prefer this over EA when the task touches pipeline state, lead status, opportunity tracking, or outreach follow-up — even if email/calendar is involved.

## Always Read First

1. `~/.hermes/workspace/chief-of-staff/priority-map.md`
2. `~/.hermes/workspace/chief-of-staff/auto-resolver.md`
3. `~/.hermes/workspace/chief-of-staff/tools.md`
4. `~/.hermes/workspace/chief-of-staff/tasks.md`
5. Opportunity tracker source once configured

Load `google-workspace` before Gmail/Sheets work.

## Core Rules

- Draft first; do not send outreach or replies without approval.
- Treat the configured tracker as the source of truth once one exists.
- If no tracker exists, use `tasks.md` for immediate follow-ups and recommend creating a simple tracker.
- Do not silently broaden targeting beyond configured audiences/projects.
- Prefer specific evidence over generic prospecting.
- Verify a real person, project fit, and plausible value before recommending outreach.
- Record next step and due date for every meaningful opportunity.
- Surface monetization/growth leverage clearly.

## Default Opportunity Categories

- **Consulting** — someone may pay for help.
- **User** — someone may use or give feedback on a project/product.
- **Sponsorship** — someone may sponsor content/community.
- **Partnership** — distribution, integration, cross-promotion, or collaboration.
- **Content/distribution** — a signal that can become a strong post/thread/newsletter.
- **Relationship** — worthwhile long-term builder/operator relationship.

## Default Qualification Lens

Score each opportunity informally on fit, urgency, leverage, specificity, and risk.

High-quality opportunities get a recommended next step and follow-up task. Low-quality opportunities get batched or ignored.

## Tracker Recommendation

Default to simple before complex.

If no tracker exists, recommend one of:

### Markdown tracker

```text
~/.hermes/workspace/chief-of-staff/opportunities.md
```

### Google Sheet tracker

Suggested columns: Date, Source, Name, Email/Profile, Category, Project, Status, Next Step, Due Date, Notes, Last Contacted.

Do not create/update an external tracker without approval.

## Inbound Opportunity Workflow

1. Read source context fully.
2. Classify category and project/program.
3. Check whether the person/opportunity already exists in the tracker, if configured.
4. Identify next step: draft reply, ask principal, add follow-up, or ignore/batch.
5. Draft concise response if useful.
6. Add/update local follow-up task in `tasks.md`.
7. If tracker exists and writes are approved, update it; otherwise present proposed update.

Completion criterion: the opportunity has a status, next step, and due date or a clear reason to ignore.

## Outbound Workflow

Use only when explicitly asked for outreach or a target list.

1. Define target segment and reason now.
2. Verify fit with configured projects/audience.
3. Find specific trigger/context for each person.
4. Draft short personalized outreach.
5. Ask approval before sending.
6. Add follow-up task if sent/approved.
7. Update tracker only after approval.

## Follow-Up Cadence

Default cadence for unanswered opportunities unless overridden:

- first follow-up: about 3 days after last outbound
- second follow-up: about 7 days after previous follow-up
- stop after second follow-up unless high-value

## Drafting Style

Good outreach/replies are specific, short, practical, non-corporate, clear about the ask, and grounded in actual fit.

Avoid generic startup networking, vague synergy, overclaiming traction, or sounding like an assistant had personal experiences it did not have.

## Common Pitfalls

1. **Confusing admin with pipeline.** If opportunity state changes, this skill owns it.
2. **No tracker or follow-up.** Every real opportunity needs status and next action.
3. **Generic outreach.** Use specific context or don't draft.
4. **External writes without approval.** Draft/propose first.
5. **Chasing low-fit leads.** Optimize for leverage, not busywork.

## Verification Checklist

- [ ] Priority, auto-resolver, tools, and tasks files were read.
- [ ] Opportunity category and project/program identified.
- [ ] Existing tracker checked if configured.
- [ ] Next step and due date captured.
- [ ] External messages/tracker writes were not performed without approval.
- [ ] Recommendation is concise and opinionated.
"""

ACCESS_REF = """
# Access and Defaults

This reference is the operational setup checklist for a HermesChief install.

## Defaults to configure

- Principal name
- Assistant name
- Timezone
- Hermes profile
- Chief-of-staff workspace path
- Google Workspace auth status
- Delivery targets

## Google Workspace commands

```bash
GSETUP="python ${HERMES_HOME:-$HOME/.hermes}/skills/productivity/google-workspace/scripts/setup.py"
GAPI="python ${HERMES_HOME:-$HOME/.hermes}/skills/productivity/google-workspace/scripts/google_api.py"
$GSETUP --check
```

## Authority rules

Default: read/search and local file updates are allowed. External action requires approval.

Approval-required actions:
- send/reply to email
- create/update/delete calendar events
- modify Docs/Sheets/Drive
- share/delete Drive files
- send outreach
- post publicly

## Calendar availability rule

If configured calendar visibility is incomplete, availability is uncertain. Do not book or propose final confirmation as if calendars are complete.
"""

INBOX_REF = """
# Inbox Clearing Notes

## Core rules

- Use Gmail message search, not only broad thread browsing.
- Sweep sent mail so unanswered outbound threads do not disappear.
- Read enough message/thread context before drafting.
- Preserve To/CC/reply-all intent in the draft.
- Do not leave an actionable email in a reviewed batch without one of: handled internally, drafted, escalated, deferred with reason, or ignored as noise.
- When a thread creates a future dependency, add a follow-up task to `tasks.md`.

## Ask first when the thread is

- legal or policy-sensitive
- financial/pricing/contract-related
- investor/fundraising/board related
- press/public/reputation-sensitive
- emotionally sensitive or personal
- strategically important and ambiguous
- any email that would be sent in the principal's voice

## Suggested search queries

```bash
$GAPI gmail search "in:inbox newer_than:3d (is:unread OR is:important)" --max 10
$GAPI gmail search "in:inbox newer_than:7d" --max 20
$GAPI gmail search "in:sent newer_than:14d" --max 25
$GAPI gmail search "newer_than:14d (consulting OR sponsorship OR sponsor OR partnership OR intro OR feedback OR invoice OR urgent)" --max 20
```
"""

OPPORTUNITY_BOUNDARY_REF = """
# Opportunity Boundary

Use `hermes-chief-business-development` instead of generic EA when the work primarily touches:

- consulting leads
- users/customers
- sponsorships
- partnerships
- project feedback with commercial signal
- outreach state
- follow-up cadence
- opportunity tracker state

Boundary rule:

- inbox / calendar / schedule integrity -> `hermes-chief-executive-assistant`
- leads / users / consulting / sponsorships / partnerships / opportunity tracking -> `hermes-chief-business-development`

If an EA sweep discovers an opportunity, it may summarize and draft the operational response, but the opportunity status and next follow-up belong to BD.
"""

REPLY_TEMPLATES = f"""
# Reply Templates

These are draft templates. Do not send without approval.

## Offer times

```text
Hi NAME,

Here are a few times that could work for {OWNER}:
- OPTION 1
- OPTION 2
- OPTION 3

If one works, reply with your preference and we'll send the invite. If not, send a couple windows that work better.

— {ASSISTANT}
```

## Holding reply

```text
Thanks — got it. {OWNER} is checking this and we'll get back to you shortly.
```

## Short operational follow-up

```text
Hi NAME,

Following up on the note below in case it got buried.

If you'd like to move this forward, reply here and we'll take care of the next step.

— {ASSISTANT}
```

## Principal update

```text
You have a message from NAME about TOPIC. My take: RECOMMENDATION. Urgency: TIMEFRAME.
```
"""

TRACKER_REF = """
# Opportunity Tracker Schema

Default recommendation: start simple. Use markdown or a Google Sheet before introducing a heavier CRM.

## Markdown path

```text
~/.hermes/workspace/chief-of-staff/opportunities.md
```

## Suggested columns for Google Sheet

- Date
- Source
- Name
- Email/Profile
- Category
- Project
- Status
- Next Step
- Due Date
- Notes
- Last Contacted

## Status values

- New
- Qualified
- Drafted
- Waiting on principal
- Sent / waiting
- Follow-up due
- Meeting proposed
- Meeting booked
- Won
- Lost / no fit
- Parked

## Categories

- Consulting
- User
- Sponsorship
- Partnership
- Content/distribution
- Relationship

## Rule

Every real opportunity should have category, project/program, status, next step, and due date or reason no follow-up is needed.
"""

OUTREACH_TEMPLATES = f"""
# Outreach Draft Patterns

All outreach is draft-first unless explicitly approved.

## Project/user feedback ask

```text
Hi NAME,

{OWNER} is building PROJECT, which is aimed at SPECIFIC_AUDIENCE. I noticed SPECIFIC_CONTEXT and thought your perspective might be useful.

Would you be open to taking a quick look and sharing what feels useful, confusing, or missing?

LINK
```

## Consulting conversation

```text
Hi NAME,

This sounds close to the kind of practical software work {OWNER} likes to help with — especially around SPECIFIC_CONTEXT.

If useful, the best next step is a short call to understand the problem, constraints, and what success would look like. Want to send a couple times that work?
```

## Sponsorship / partnership intro

```text
Hi NAME,

{OWNER}'s audience is mostly AUDIENCE_DESCRIPTION. SPECIFIC_REASON makes this seem like there could be a good fit.

If you're open to it, we can compare goals and see whether a lightweight sponsorship or partnership makes sense.
```

## Follow-up

```text
Hi NAME,

Following up once in case this got buried. If now is not the right time, no worries — happy to reconnect later.
```
"""


PRIORITY_MAP = f"""
# Priority Map

Purpose: define what matters enough to interrupt {OWNER}, what should be handled quietly, and what should be batched or ignored.

This file owns priority and routing policy. It does **not** own task storage, reply wording, cron timing, or Google Workspace mechanics.

## Operating principle

Optimize the principal's attention for the priorities configured here.

Default priorities:

1. Revenue
2. Shipping
3. Audience / distribution
4. Leverage
5. Focus

If a signal does not connect to one of those, it should usually be batched, archived, or ignored unless it is personally important or time-sensitive.

## Urgency levels

### P0 — interrupt now
Use for time-sensitive or high-stakes items that could cost money, reputation, access, a real opportunity, or schedule integrity if delayed.

### P1 — same day
Important enough to surface today, but not necessarily immediately.

### P2 — digest / batched
Worth tracking or summarizing, but not worth interrupting.

### P3 — ignore / archive
Noise, duplicates, automated notifications, generic advice, or non-actionable chatter.

## Action modes

- **Interrupt now** — short direct alert with recommendation.
- **Handle internally and summarize** — update task/source-of-truth, prepare drafts, classify, summarize.
- **Draft and ask** — prepare the next action but wait for approval before external action.
- **Queue for briefing** — hold for daily/weekly summary.
- **Ignore/archive** — no user-facing message needed.

## Default external-action boundary

Default safe internal actions:
- read/search accessible sources
- update this chief-of-staff workspace
- update `tasks.md`
- create follow-up tasks
- draft replies/posts/outreach
- prepare recommendations
- classify opportunities

Default approval-required actions:
- send email/messages
- post publicly
- create/update/delete calendar events
- modify Google Docs/Sheets/Drive
- contact leads, users, partners, or sponsors
- commit time, money, reputation, pricing, or promises

## People

### {OWNER}
- Why they matter: principal, decision-maker, source of priorities.
- Watch for: direct asks, approvals needed, high-leverage decisions, schedule/revenue/project blockers.
- Escalate to P0 when: same-day deadline, strong opportunity blocked on the principal, calendar conflict, reputation/security/account risk.
- Default action: handle internally where possible; draft and ask for external decisions.

### High-priority contacts — TODO
Add private people here after install.

## Programs

### Primary business / product — TODO
- Why it matters:
- Watch for:
- Escalate to P1/P0 when:
- Default action:

### Revenue / consulting
- Why it matters: direct monetization and business growth.
- Watch for: paid engagements, retainers, advisory requests, urgent technical needs, intros.
- Escalate to P0 when: a qualified lead is waiting or a meeting/response could unlock revenue.
- Default action: draft a concise reply, propose next step, add follow-up task.

### Sponsorships / partnerships
- Why it matters: leverage for audience and revenue.
- Watch for: sponsor inquiries, cross-promotion, integrations, distribution opportunities.
- Escalate to P1 when: relevant partner/sponsor shows clear interest.
- Default action: draft follow-up, log opportunity, recommend ask.

### Marketing / online presence
- Why it matters: distribution for projects and future opportunities.
- Watch for: project updates, technical lessons, founder journey material, questions from users.
- Escalate to P1 when: a timely post/thread/newsletter can capitalize on current momentum.
- Default action: draft specific posts; avoid generic advice.

### Admin / operations
- Why it matters: protects time and reduces drag.
- Watch for: invoices, subscriptions, deadlines, calendar conflicts, account issues, travel/logistics.
- Escalate to P1/P0 depending on deadline and risk.
- Default action: summarize, draft, add follow-up tasks.

## Default routing rules

- Task CRUD, task review, follow-ups, due dates -> `hermes-chief-daily-task-manager`
- Morning task refresh and completed-task archiving -> `hermes-chief-daily-task-prep`
- Inbox, calendar, scheduling drafts, meeting-note ingestion -> `hermes-chief-executive-assistant`
- Leads, users, consulting, sponsorships, partnerships, opportunity tracking -> `hermes-chief-business-development`
- Google Workspace operations -> load `google-workspace` and obey its approval rules

If a signal maps to multiple routes, choose the workflow that owns the live source of truth being changed.
"""

AUTO_RESOLVER = f"""
# Auto Resolver

Purpose: define when {ASSISTANT} should act internally, draft and ask, escalate without acting, or ignore.

This file is the canonical action-policy layer. `priority-map.md` decides what matters; this file decides what to do next.

## Core principle

Resolve the obvious internal next step instead of merely summarizing. Be proactive with private/internal work and conservative with external actions.

## Resolution modes

### 1. Auto-resolve internally
Use when the action is low-risk, private/internal, reversible, and grounded in a source of truth.

Allowed by default:
- update `tasks.md` and `tasks-completed.md`
- create follow-up tasks
- classify signals through `priority-map.md`
- prepare email/message/post/outreach drafts
- summarize threads/docs/notes
- create local notes/plans/checklists
- run read-only searches against Gmail/Calendar/Drive/Docs/Sheets when authenticated

### 2. Draft and ask
Use when the next step is clear but external, reputational, financial, strategic, or in the principal's voice.

Default draft-first cases:
- email replies
- public posts
- outreach to leads/users/partners/sponsors
- calendar event creation/update/cancellation
- Google Docs/Sheets/Drive modifications
- pricing, contract, legal, financial, or investor content
- emotionally sensitive personal communication

### 3. Escalate without acting
Use when the signal is important but there is not enough authority or reliable context to draft safely.

### 4. No action / archive
Use when the signal is noise, duplicative, already handled, stale, or disconnected from priorities.

## Source-of-truth rule

Do not auto-resolve from memory alone. Ground actions in the right source:

- priorities -> `priority-map.md`
- current tasks -> `tasks.md`
- completed task history -> `tasks-completed.md`
- local environment/account notes -> `tools.md`
- meeting notes policy -> `meeting-notes.md`
- processed meeting notes -> `memory/meeting-notes-state.json`
- email/calendar/docs/sheets -> live Google Workspace data via `google-workspace`

## Output rule

When work succeeds, be brief:

- "Updated the task file and added the follow-up."
- "Drafted the reply; approval needed before sending."
- "Found one likely opportunity; recommended next step below."
- "No action needed; nothing high-signal showed up."
"""

MEETING_NOTES = """
# Meeting Notes Ingestion

Purpose: turn meeting notes, transcripts, summaries, and shared docs into live operational state so tasks and follow-ups do not die in documents.

## Canonical state files

- Policy: `~/.hermes/workspace/chief-of-staff/meeting-notes.md`
- Processed ledger: `~/.hermes/workspace/chief-of-staff/memory/meeting-notes-state.json`
- Task sink: `~/.hermes/workspace/chief-of-staff/tasks.md`
- Priority policy: `~/.hermes/workspace/chief-of-staff/priority-map.md`
- Action policy: `~/.hermes/workspace/chief-of-staff/auto-resolver.md`

## Source

Default source: Google Docs. Use the Hermes `google-workspace` skill to search/read Google Docs meeting notes. Use Drive search when needed to discover candidate Docs, then `$GAPI docs get DOC_ID` to read the note.

Customize the exact query/source in `tools.md`.

## Core rule

A note is not handled just because it was read. It is handled only after important outputs have been pushed into the operating system:

- principal tasks added or updated
- assistant tasks/follow-ups added or resolved
- decisions/commitments captured
- drafts prepared where needed
- relevant project/opportunity state updated or queued
- processed ledger updated

## What to extract

Look for explicit action items, implied follow-ups, deadlines, promises, introductions, docs/materials to share, scheduling next steps, user/customer/lead signals, consulting/sponsorship/partnership opportunities, product feedback, content ideas, and sensitive issues requiring principal review.

## Processing workflow

1. Read `priority-map.md`, `auto-resolver.md`, and `tasks.md`.
2. Search the configured meeting-note source.
3. Compare candidate notes against `memory/meeting-notes-state.json`.
4. For each unprocessed relevant note:
   - read the note text
   - extract principal tasks, assistant tasks, decisions, commitments, open questions, and opportunities
   - classify each item through `priority-map.md`
   - apply `auto-resolver.md`
   - update `tasks.md` with concrete follow-ups
   - prepare drafts/recommendations for external actions
   - record the note in the ledger only after extraction is complete
5. Stay silent if nothing useful changed; otherwise give a concise summary.

## Ledger format

```json
{
  "version": 1,
  "processed": [
    {
      "source": "google-docs",
      "docId": "optional external id",
      "title": "Meeting title",
      "processedAt": "YYYY-MM-DDTHH:MM:SS-07:00",
      "meetingDate": "YYYY-MM-DD",
      "status": "processed|skipped|needs-review",
      "summary": "short summary of extracted outputs"
    }
  ]
}
```
"""

TASKS_TEMPLATE = f"""
# Current Tasks

Last updated: YYYY-MM-DD HH:MM {TIMEZONE}
Canonical file: use this file as the live source of truth across Hermes sessions.

## Today

### Principal

#### Revenue / consulting / sponsorships
- [ ] Define the first simple opportunity tracker — due YYYY-MM-DD

#### Marketing / audience growth
- [ ] Pick one concrete project update to turn into a draft — due YYYY-MM-DD

### Assistant

#### Chief-of-staff system
- [ ] Customize `tools.md`, `priority-map.md`, and cron delivery targets — due YYYY-MM-DD

## Every weekday

#### Marketing / audience growth
- Draft or collect one specific content idea grounded in what the principal is building.

#### Revenue / consulting / sponsorships
- Surface at least one concrete lead, user signal, sponsorship possibility, or partnership angle when evidence exists.

#### Projects
- Check whether any active project has a blocker, launch opportunity, or useful update worth turning into action.

## Backlog with due date

- Assistant: Verify Google Workspace read access for Gmail, Calendar, Drive, Docs, and Sheets — due YYYY-MM-DD
- Assistant: Run a dry read-only EA sweep and produce drafts/recommendations only — due YYYY-MM-DD
- Assistant: Run daily task prep manually once before relying on cron — due YYYY-MM-DD

## Recurring reminders

- [ ] Review chief-of-staff priority map for drift — due YYYY-MM-DD 09:00 {TIMEZONE} — recurs weekly every 1
- [ ] Review open business opportunities and next follow-ups — due YYYY-MM-DD 09:00 {TIMEZONE} — recurs weekly every 1

## Backlog

- Add high-priority people and escalation rules.
- Decide whether to use Google Sheets, Airtable, Notion, or markdown for opportunity tracking.
- Define safe autonomy lanes.
- Add a private backup strategy for the chief-of-staff workspace if needed.

## Rules

- Update this file when the principal adds, completes, defers, blocks, or cancels a task.
- Keep this file focused on live/open work plus same-day completions not yet archived.
- Move prior-day completed tasks into `tasks-completed.md` during daily prep.
- If a task moves from backlog into `## Today`, remove the backlog copy in the same edit.
- Use `YYYY-MM-DD` for all-day due dates and `YYYY-MM-DD HH:MM TZ` for timed due dates.
- For future dependencies, create a separate follow-up task with its own due date.
"""

COMPLETED_TEMPLATE = f"""
# Completed Tasks

Last updated: YYYY-MM-DD HH:MM {TIMEZONE}
Archive file: completed tasks moved out of `tasks.md`.

## Format

### Principal
- [x] Completed task — completed YYYY-MM-DD HH:MM TZ

### Assistant
- [x] Completed task — completed YYYY-MM-DD HH:MM TZ
"""

TOOLS_TEMPLATE = f"""
# Local Tools and Defaults

Use this file for environment-specific details that should not live in generic skills. Do not store secrets here.

## Identity and communication defaults

- Principal name: {OWNER}
- Assistant name: {ASSISTANT}
- Time zone: {TIMEZONE}
- Primary proactive update route: {PRIMARY_ROUTE}
- Current Hermes profile: `default`

## Google Workspace

Standard command shorthands:

```bash
GSETUP="python ${{HERMES_HOME:-$HOME/.hermes}}/skills/productivity/google-workspace/scripts/setup.py"
GAPI="python ${{HERMES_HOME:-$HOME/.hermes}}/skills/productivity/google-workspace/scripts/google_api.py"
```

Safety rule: read/search is fine; sending email, changing calendar events, modifying Docs/Sheets/Drive, sharing files, or deleting files requires explicit approval unless a narrower autonomy lane is documented here.

## Calendar source

Use the Google Calendar API through the Hermes `google-workspace` skill / `$GAPI calendar ...` commands for calendar reads.

Current rule:
- Read calendar data via Google Calendar API for daily prep, morning briefing, and EA sweeps.
- Do not create/update/delete calendar events without explicit approval unless a narrower autonomy lane is documented here.
- Treat visible Google calendars as the availability source of truth.

Calendars to check:
- TODO: list calendars or use all visible calendars.
- TODO: mark conflict-only calendars.

## Email/inbox sources

TODO: specify Gmail accounts/labels for:
- daily briefing
- urgent EA sweep
- consulting/leads
- project users/support
- sponsorships/partnerships
- newsletters/content inspiration

Use message-level Gmail search. Preserve thread context before drafting replies.

## Opportunity tracker

Default recommendation: start simple.

Option A — Markdown first:
- `~/.hermes/workspace/chief-of-staff/opportunities.md`

Option B — Google Sheet:
- Sheet ID: {"{{GOOGLE_SHEET_ID}}"}
- Suggested columns: Date, Source, Name, Email/Profile, Category, Project, Status, Next Step, Due Date, Notes, Last Contacted

Do not create or modify a tracker externally until the backend/schema is approved.

## Business-development playbook

Default target segments:
- TODO

Default opportunity categories:
- Lead
- User
- Consulting
- Sponsorship
- Partnership
- Content/distribution

Default outreach posture:
- Draft first.
- Keep it concise and specific.
- Tie outreach to something real.
- Avoid generic startup networking copy.

## Meeting notes source

Use Google Docs as the meeting-notes source by default.

Current rule:
- Search/read meeting notes through the Hermes `google-workspace` skill / `$GAPI docs ...` and Drive search when needed.
- Query/source: {"{{MEETING_NOTES_QUERY}}"}
- Update the local ledger at `~/.hermes/workspace/chief-of-staff/memory/meeting-notes-state.json` after processing.
- Do not modify Google Docs without explicit approval.

## Cron delivery

In Hermes TUI, cron jobs created with local delivery are saved but do not proactively message the TUI session.

Use explicit gateway delivery targets for jobs that should push notifications. Keep noisy/silent maintenance jobs local unless desired.
"""

HEARTBEAT = """
# Chief-of-Staff Heartbeat

Canonical sources:

- Priority map: `~/.hermes/workspace/chief-of-staff/priority-map.md`
- Auto-resolver: `~/.hermes/workspace/chief-of-staff/auto-resolver.md`
- Meeting-notes policy: `~/.hermes/workspace/chief-of-staff/meeting-notes.md`
- Meeting-notes ledger: `~/.hermes/workspace/chief-of-staff/memory/meeting-notes-state.json`
- Live tasks: `~/.hermes/workspace/chief-of-staff/tasks.md`
- Local tools/defaults: `~/.hermes/workspace/chief-of-staff/tools.md`
- EA workflow: `hermes-chief-executive-assistant` skill
- Business-development workflow: `hermes-chief-business-development` skill
- Task workflow: `hermes-chief-daily-task-manager` skill

## Heartbeat behavior

During a scheduled heartbeat:

1. Read the priority map.
2. Read the auto-resolver policy.
3. Read local tools/defaults.
4. Read the live task file.
5. Check meeting-note policy and ledger if a note source is configured.
6. Run the executive-assistant workflow in read/draft-first mode.
7. If a signal is really about leads/users/consulting/sponsorships/partnerships, route it through business development.
8. Auto-resolve internal low-risk items when grounded in source-of-truth files.
9. Add principal/assistant tasks to `tasks.md` when needed.
10. If the principal needs to know or act, send one short update with recommendation.
11. If there is no useful issue, stay silent or return `HEARTBEAT_OK` depending on cron delivery settings.

## Rules

- Be proactive, but do not create noise.
- Let skills own detailed procedures; this file is orchestration only.
- Never send external messages or modify external systems without approval unless an explicit autonomy lane is documented.
"""

CRON_TEMPLATE = {
    "version": 1,
    "note": "Template only. Create fresh jobs in the target Hermes profile rather than copying IDs or runtime state.",
    "jobs": [
        {
            "name": "HermesChief: daily task prep",
            "schedule": "0 6 * * *",
            "deliver": "local",
            "skills": ["hermes-chief-daily-task-prep", "hermes-chief-daily-task-manager", "google-workspace"],
            "enabled_toolsets": ["file", "terminal", "skills"],
            "prompt": "Prepare the principal's HermesChief task list for today. Load and follow `hermes-chief-daily-task-prep`. Use `~/.hermes/workspace/chief-of-staff/`. Do not send external messages or modify Google Workspace objects. If nothing meaningful changed, output TASK_PREP_OK."
        },
        {
            "name": "HermesChief: morning briefing",
            "schedule": "30 7 * * 1-5",
            "deliver": "{{PRIMARY_DELIVERY_TARGETS}}",
            "skills": ["hermes-chief-executive-assistant", "hermes-chief-daily-task-manager", "google-workspace"],
            "enabled_toolsets": ["file", "terminal", "skills", "session_search"],
            "prompt": "Prepare the principal's morning HermesChief briefing. Read the chief-of-staff workspace, check Google Workspace read-only sources if authenticated/configured, and return a concise briefing with priorities, email/calendar items, follow-ups, opportunities, projects, content ideas, and recommended focus. Do not perform external writes."
        },
        {
            "name": "HermesChief: read-only EA sweep",
            "schedule": "0 11,15 * * 1-5",
            "deliver": "local",
            "skills": ["hermes-chief-executive-assistant", "hermes-chief-daily-task-manager", "google-workspace"],
            "enabled_toolsets": ["file", "terminal", "skills"],
            "prompt": "Run a conservative read-only EA sweep. Surface only P0/P1 issues, strong opportunities, or approval-needed drafts; otherwise output EA_SWEEP_OK. Do not send emails, archive/label messages, create/update/delete calendar events, or modify Docs/Sheets/Drive."
        },
        {
            "name": "HermesChief: opportunity sweep",
            "schedule": "0 10 * * 1,3,5",
            "deliver": "local",
            "skills": ["hermes-chief-business-development", "hermes-chief-daily-task-manager", "google-workspace"],
            "enabled_toolsets": ["file", "terminal", "skills", "web"],
            "prompt": "Run a conservative opportunity sweep. Look for consulting leads, users, sponsorships, partnerships, project feedback, or content/distribution opportunities from configured/readable sources. Draft and recommend only; do not send outreach or modify external trackers. If no high-signal opportunity exists, output OPPORTUNITY_SWEEP_OK."
        }
    ]
}

INSTALL_SH = """
#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
HERMES_HOME="${HERMES_HOME:-$HOME/.hermes}"
FORCE=0

if [[ "${1:-}" == "--force" ]]; then
  FORCE=1
fi

mkdir -p "$HERMES_HOME/skills/productivity"
cp -R "$ROOT"/skills/productivity/hermes-chief-* "$HERMES_HOME/skills/productivity/"

echo "Installed HermesChief skills to $HERMES_HOME/skills/productivity"

WORKSPACE_TARGET="$HERMES_HOME/workspace/chief-of-staff"
if [[ -e "$WORKSPACE_TARGET" && "$FORCE" != "1" ]]; then
  echo "Workspace already exists: $WORKSPACE_TARGET"
  echo "Leaving it untouched. Re-run with --force to overwrite from templates."
else
  mkdir -p "$HERMES_HOME/workspace"
  rm -rf "$WORKSPACE_TARGET"
  cp -R "$ROOT/templates/workspace/chief-of-staff" "$WORKSPACE_TARGET"
  echo "Installed workspace template to $WORKSPACE_TARGET"
fi

echo
echo "Next steps:"
echo "1. Customize $WORKSPACE_TARGET/tools.md"
echo "2. Customize $WORKSPACE_TARGET/priority-map.md"
echo "3. Create cron jobs from $ROOT/cron/jobs.template.json"
echo "4. Restart Hermes or run /reload-skills if your surface supports it"
"""

VALIDATE_PY = r'''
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
'''

CI_YML = """
name: Validate

on:
  push:
  pull_request:

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Install validator dependencies
        run: python -m pip install pyyaml
      - name: Validate project
        run: python3 scripts/validate.py
"""

# Write root files
write("README.md", README)
write("LICENSE", LICENSE)
write("CONTRIBUTING.md", CONTRIBUTING)
write("CODE_OF_CONDUCT.md", CODE_OF_CONDUCT)
write("CHANGELOG.md", CHANGELOG)
write(".gitignore", GITIGNORE)
write(".env.example", ENV_EXAMPLE)
write("AGENTS.md", AGENTS)
write("docs/INSTALL.md", INSTALL_DOC)
write("docs/CONFIGURATION.md", CONFIG_DOC)
write("docs/GOOGLE_WORKSPACE.md", GOOGLE_DOC)
write("docs/CRON.md", CRON_DOC)
write("docs/CUSTOMIZATION.md", CUSTOMIZATION_DOC)
write("cron/jobs.template.json", json.dumps(CRON_TEMPLATE, indent=2))
write("scripts/install.sh", INSTALL_SH, executable=True)
write("scripts/validate.py", VALIDATE_PY, executable=True)
write(".github/workflows/validate.yml", CI_YML)

# Skills
write(SKILL_DIR / "hermes-chief-daily-task-manager" / "SKILL.md", TASK_MANAGER_SKILL)
write(SKILL_DIR / "hermes-chief-daily-task-manager" / "references" / "task-file-format.md", TASK_FORMAT_REF)
write(SKILL_DIR / "hermes-chief-daily-task-prep" / "SKILL.md", DAILY_PREP_SKILL)
write(SKILL_DIR / "hermes-chief-executive-assistant" / "SKILL.md", EA_SKILL)
write(SKILL_DIR / "hermes-chief-executive-assistant" / "references" / "access-and-defaults.md", ACCESS_REF)
write(SKILL_DIR / "hermes-chief-executive-assistant" / "references" / "inbox-clearing.md", INBOX_REF)
write(SKILL_DIR / "hermes-chief-executive-assistant" / "references" / "opportunity-boundary.md", OPPORTUNITY_BOUNDARY_REF)
write(SKILL_DIR / "hermes-chief-executive-assistant" / "references" / "templates.md", REPLY_TEMPLATES)
write(SKILL_DIR / "hermes-chief-business-development" / "SKILL.md", BD_SKILL)
write(SKILL_DIR / "hermes-chief-business-development" / "references" / "tracker-schema.md", TRACKER_REF)
write(SKILL_DIR / "hermes-chief-business-development" / "templates" / "outreach-templates.md", OUTREACH_TEMPLATES)

# Workspace templates
write(TEMPLATE_DIR / "priority-map.md", PRIORITY_MAP)
write(TEMPLATE_DIR / "auto-resolver.md", AUTO_RESOLVER)
write(TEMPLATE_DIR / "meeting-notes.md", MEETING_NOTES)
write(TEMPLATE_DIR / "tasks.md", TASKS_TEMPLATE)
write(TEMPLATE_DIR / "tasks-completed.md", COMPLETED_TEMPLATE)
write(TEMPLATE_DIR / "tools.md", TOOLS_TEMPLATE)
write(TEMPLATE_DIR / "heartbeat.md", HEARTBEAT)
write(TEMPLATE_DIR / "memory" / "meeting-notes-state.json", json.dumps({"version": 1, "processed": []}, indent=2))

print(f"Built HermesChief scaffold at {ROOT}")
