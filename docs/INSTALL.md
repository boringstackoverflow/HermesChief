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

- `skills/productivity/hermes-chief-*` to `${HERMES_HOME:-$HOME/.hermes}/skills/productivity/`
- `templates/workspace/chief-of-staff` to `${HERMES_HOME:-$HOME/.hermes}/workspace/chief-of-staff`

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
