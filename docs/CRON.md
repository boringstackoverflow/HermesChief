# Cron Jobs

HermesChief ships cron templates, not live job IDs.

Use:

```text
cron/jobs.template.json
```

Create jobs through Hermes' cron UI/tool/CLI and customize delivery.

## Recommended jobs

1. Daily task prep — silent/local
2. Morning briefing — pushed to Telegram/email/etc.
3. Read-only EA sweep — local unless there is actionable output
4. Opportunity sweep — local unless high-signal

## Delivery

In Hermes TUI, default/local delivery does not push a notification into the active chat. Use explicit gateway targets for proactive delivery:

```text
telegram:CHAT_ID
email
telegram:CHAT_ID,email
all
```

Do not use real chat IDs in public templates.
