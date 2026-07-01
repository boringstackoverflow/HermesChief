# Chief-of-Staff Heartbeat

Canonical sources:

- Priority map: `~/.hermes/workspace/chief-of-staff/priority-map.md`
- Auto-resolver: `~/.hermes/workspace/chief-of-staff/auto-resolver.md`
- Meeting-notes policy: `~/.hermes/workspace/chief-of-staff/meeting-notes.md`
- Meeting-notes ledger: `~/.hermes/workspace/chief-of-staff/memory/meeting-notes-state.json`
- Live tasks: `~/.hermes/workspace/chief-of-staff/tasks.md`
- Local tools/defaults: `~/.hermes/workspace/chief-of-staff/tools.md`
- EA workflow: `hermes-chief-executive-assistant` skill
- Business-development workflow: `hermes-chief-business-development` skill
- Task workflow: `hermes-chief-daily-task-manager` skill

## Heartbeat behavior

During a scheduled heartbeat:

1. Read the priority map.
2. Read the auto-resolver policy.
3. Read local tools/defaults.
4. Read the live task file.
5. Check meeting-note policy and ledger if a note source is configured.
6. Run the executive-assistant workflow in read/draft-first mode.
7. If a signal is really about leads/users/consulting/sponsorships/partnerships, route it through business development.
8. Auto-resolve internal low-risk items when grounded in source-of-truth files.
9. Add principal/assistant tasks to `tasks.md` when needed.
10. If the principal needs to know or act, send one short update with recommendation.
11. If there is no useful issue, stay silent or return `HEARTBEAT_OK` depending on cron delivery settings.

## Rules

- Be proactive, but do not create noise.
- Let skills own detailed procedures; this file is orchestration only.
- Never send external messages or modify external systems without approval unless an explicit autonomy lane is documented.
