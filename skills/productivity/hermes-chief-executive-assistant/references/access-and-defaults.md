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
