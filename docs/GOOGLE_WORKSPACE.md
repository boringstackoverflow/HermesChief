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
