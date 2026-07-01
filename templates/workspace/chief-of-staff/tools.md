# Local Tools and Defaults

Use this file for environment-specific details that should not live in generic skills. Do not store secrets here.

## Identity and communication defaults

- Principal name: {{OWNER_NAME}}
- Assistant name: {{ASSISTANT_NAME}}
- Time zone: {{TIMEZONE}}
- Primary proactive update route: {{PRIMARY_DELIVERY_TARGETS}}
- Current Hermes profile: `default`

## Google Workspace

Standard command shorthands:

```bash
GSETUP="python ${HERMES_HOME:-$HOME/.hermes}/skills/productivity/google-workspace/scripts/setup.py"
GAPI="python ${HERMES_HOME:-$HOME/.hermes}/skills/productivity/google-workspace/scripts/google_api.py"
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
- Sheet ID: {{GOOGLE_SHEET_ID}}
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
- Query/source: {{MEETING_NOTES_QUERY}}
- Update the local ledger at `~/.hermes/workspace/chief-of-staff/memory/meeting-notes-state.json` after processing.
- Do not modify Google Docs without explicit approval.

## Cron delivery

In Hermes TUI, cron jobs created with local delivery are saved but do not proactively message the TUI session.

Use explicit gateway delivery targets for jobs that should push notifications. Keep noisy/silent maintenance jobs local unless desired.
