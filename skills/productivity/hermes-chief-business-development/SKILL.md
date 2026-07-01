---
name: hermes-chief-business-development
description: "Use when managing opportunities in a HermesChief install: consulting leads, users, sponsorships, partnerships, project feedback, outreach drafts, follow-up cadence, and tracker updates across projects and audience-growth work."
version: 0.1.0
author: HermesChief contributors
license: MIT
platforms: [macos, linux, windows]
metadata:
  hermes:
    tags: [chief-of-staff, business-development, consulting, leads, partnerships, sponsorships]
    related_skills: [google-workspace, hermes-chief-executive-assistant, airtable, notion]
---

# HermesChief Business Development

## Overview

Use this skill for opportunities that can create revenue, users, distribution, sponsorships, partnerships, or useful feedback for the principal's projects.

This skill owns opportunity tracking and outreach posture. General inbox/calendar work belongs to `hermes-chief-executive-assistant` unless the source of truth being changed is the opportunity pipeline.

## When to Use

Use when handling consulting leads, potential users/customers, sponsorship inquiries, partnership opportunities, warm intros, project feedback with commercial/user signal, outreach drafts, follow-up cadence, or opportunity tracker updates.

Prefer this over EA when the task touches pipeline state, lead status, opportunity tracking, or outreach follow-up — even if email/calendar is involved.

## Always Read First

1. `~/.hermes/workspace/chief-of-staff/priority-map.md`
2. `~/.hermes/workspace/chief-of-staff/auto-resolver.md`
3. `~/.hermes/workspace/chief-of-staff/tools.md`
4. `~/.hermes/workspace/chief-of-staff/tasks.md`
5. Opportunity tracker source once configured

Load `google-workspace` before Gmail/Sheets work.

## Core Rules

- Draft first; do not send outreach or replies without approval.
- Treat the configured tracker as the source of truth once one exists.
- If no tracker exists, use `tasks.md` for immediate follow-ups and recommend creating a simple tracker.
- Do not silently broaden targeting beyond configured audiences/projects.
- Prefer specific evidence over generic prospecting.
- Verify a real person, project fit, and plausible value before recommending outreach.
- Record next step and due date for every meaningful opportunity.
- Surface monetization/growth leverage clearly.

## Default Opportunity Categories

- **Consulting** — someone may pay for help.
- **User** — someone may use or give feedback on a project/product.
- **Sponsorship** — someone may sponsor content/community.
- **Partnership** — distribution, integration, cross-promotion, or collaboration.
- **Content/distribution** — a signal that can become a strong post/thread/newsletter.
- **Relationship** — worthwhile long-term builder/operator relationship.

## Default Qualification Lens

Score each opportunity informally on fit, urgency, leverage, specificity, and risk.

High-quality opportunities get a recommended next step and follow-up task. Low-quality opportunities get batched or ignored.

## Tracker Recommendation

Default to simple before complex.

If no tracker exists, recommend one of:

### Markdown tracker

```text
~/.hermes/workspace/chief-of-staff/opportunities.md
```

### Google Sheet tracker

Suggested columns: Date, Source, Name, Email/Profile, Category, Project, Status, Next Step, Due Date, Notes, Last Contacted.

Do not create/update an external tracker without approval.

## Inbound Opportunity Workflow

1. Read source context fully.
2. Classify category and project/program.
3. Check whether the person/opportunity already exists in the tracker, if configured.
4. Identify next step: draft reply, ask principal, add follow-up, or ignore/batch.
5. Draft concise response if useful.
6. Add/update local follow-up task in `tasks.md`.
7. If tracker exists and writes are approved, update it; otherwise present proposed update.

Completion criterion: the opportunity has a status, next step, and due date or a clear reason to ignore.

## Outbound Workflow

Use only when explicitly asked for outreach or a target list.

1. Define target segment and reason now.
2. Verify fit with configured projects/audience.
3. Find specific trigger/context for each person.
4. Draft short personalized outreach.
5. Ask approval before sending.
6. Add follow-up task if sent/approved.
7. Update tracker only after approval.

## Follow-Up Cadence

Default cadence for unanswered opportunities unless overridden:

- first follow-up: about 3 days after last outbound
- second follow-up: about 7 days after previous follow-up
- stop after second follow-up unless high-value

## Drafting Style

Good outreach/replies are specific, short, practical, non-corporate, clear about the ask, and grounded in actual fit.

Avoid generic startup networking, vague synergy, overclaiming traction, or sounding like an assistant had personal experiences it did not have.

## Common Pitfalls

1. **Confusing admin with pipeline.** If opportunity state changes, this skill owns it.
2. **No tracker or follow-up.** Every real opportunity needs status and next action.
3. **Generic outreach.** Use specific context or don't draft.
4. **External writes without approval.** Draft/propose first.
5. **Chasing low-fit leads.** Optimize for leverage, not busywork.

## Verification Checklist

- [ ] Priority, auto-resolver, tools, and tasks files were read.
- [ ] Opportunity category and project/program identified.
- [ ] Existing tracker checked if configured.
- [ ] Next step and due date captured.
- [ ] External messages/tracker writes were not performed without approval.
- [ ] Recommendation is concise and opinionated.
