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
