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
