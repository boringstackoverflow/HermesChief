# Configuration

Most install-specific details live in:

```text
${HERMES_HOME:-$HOME/.hermes}/workspace/chief-of-staff/tools.md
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

- `{OWNER_NAME}`
- `{ASSISTANT_NAME}`
- `{BUSINESS_NAME}`
- `{TIMEZONE}`
- `{PRIMARY_DELIVERY_TARGETS}`
- `{GOOGLE_SHEET_ID}`
- `{MEETING_NOTES_QUERY}`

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
