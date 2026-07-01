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
