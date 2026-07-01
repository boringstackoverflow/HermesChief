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
