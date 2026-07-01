# Priority Map

Purpose: define what matters enough to interrupt {{OWNER_NAME}}, what should be handled quietly, and what should be batched or ignored.

This file owns priority and routing policy. It does **not** own task storage, reply wording, cron timing, or Google Workspace mechanics.

## Operating principle

Optimize the principal's attention for the priorities configured here.

Default priorities:

1. Revenue
2. Shipping
3. Audience / distribution
4. Leverage
5. Focus

If a signal does not connect to one of those, it should usually be batched, archived, or ignored unless it is personally important or time-sensitive.

## Urgency levels

### P0 — interrupt now
Use for time-sensitive or high-stakes items that could cost money, reputation, access, a real opportunity, or schedule integrity if delayed.

### P1 — same day
Important enough to surface today, but not necessarily immediately.

### P2 — digest / batched
Worth tracking or summarizing, but not worth interrupting.

### P3 — ignore / archive
Noise, duplicates, automated notifications, generic advice, or non-actionable chatter.

## Action modes

- **Interrupt now** — short direct alert with recommendation.
- **Handle internally and summarize** — update task/source-of-truth, prepare drafts, classify, summarize.
- **Draft and ask** — prepare the next action but wait for approval before external action.
- **Queue for briefing** — hold for daily/weekly summary.
- **Ignore/archive** — no user-facing message needed.

## Default external-action boundary

Default safe internal actions:
- read/search accessible sources
- update this chief-of-staff workspace
- update `tasks.md`
- create follow-up tasks
- draft replies/posts/outreach
- prepare recommendations
- classify opportunities

Default approval-required actions:
- send email/messages
- post publicly
- create/update/delete calendar events
- modify Google Docs/Sheets/Drive
- contact leads, users, partners, or sponsors
- commit time, money, reputation, pricing, or promises

## People

### {{OWNER_NAME}}
- Why they matter: principal, decision-maker, source of priorities.
- Watch for: direct asks, approvals needed, high-leverage decisions, schedule/revenue/project blockers.
- Escalate to P0 when: same-day deadline, strong opportunity blocked on the principal, calendar conflict, reputation/security/account risk.
- Default action: handle internally where possible; draft and ask for external decisions.

### High-priority contacts — TODO
Add private people here after install.

## Programs

### Primary business / product — TODO
- Why it matters:
- Watch for:
- Escalate to P1/P0 when:
- Default action:

### Revenue / consulting
- Why it matters: direct monetization and business growth.
- Watch for: paid engagements, retainers, advisory requests, urgent technical needs, intros.
- Escalate to P0 when: a qualified lead is waiting or a meeting/response could unlock revenue.
- Default action: draft a concise reply, propose next step, add follow-up task.

### Sponsorships / partnerships
- Why it matters: leverage for audience and revenue.
- Watch for: sponsor inquiries, cross-promotion, integrations, distribution opportunities.
- Escalate to P1 when: relevant partner/sponsor shows clear interest.
- Default action: draft follow-up, log opportunity, recommend ask.

### Marketing / online presence
- Why it matters: distribution for projects and future opportunities.
- Watch for: project updates, technical lessons, founder journey material, questions from users.
- Escalate to P1 when: a timely post/thread/newsletter can capitalize on current momentum.
- Default action: draft specific posts; avoid generic advice.

### Admin / operations
- Why it matters: protects time and reduces drag.
- Watch for: invoices, subscriptions, deadlines, calendar conflicts, account issues, travel/logistics.
- Escalate to P1/P0 depending on deadline and risk.
- Default action: summarize, draft, add follow-up tasks.

## Default routing rules

- Task CRUD, task review, follow-ups, due dates -> `hermes-chief-daily-task-manager`
- Morning task refresh and completed-task archiving -> `hermes-chief-daily-task-prep`
- Inbox, calendar, scheduling drafts, meeting-note ingestion -> `hermes-chief-executive-assistant`
- Leads, users, consulting, sponsorships, partnerships, opportunity tracking -> `hermes-chief-business-development`
- Google Workspace operations -> load `google-workspace` and obey its approval rules

If a signal maps to multiple routes, choose the workflow that owns the live source of truth being changed.
