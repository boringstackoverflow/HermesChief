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
mkdir -p "${HERMES_HOME:-$HOME/.hermes}/skills/productivity"
cp -R skills/productivity/hermes-chief-* "${HERMES_HOME:-$HOME/.hermes}/skills/productivity/"
```

Copy workspace templates:

```bash
mkdir -p "${HERMES_HOME:-$HOME/.hermes}/workspace"
cp -R templates/workspace/chief-of-staff "${HERMES_HOME:-$HOME/.hermes}/workspace/"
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
GSETUP="python ${HERMES_HOME:-$HOME/.hermes}/skills/productivity/google-workspace/scripts/setup.py"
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
