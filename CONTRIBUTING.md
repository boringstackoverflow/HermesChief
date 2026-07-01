# Contributing

Thanks for improving HermesChief.

## Principles

- Keep skills portable and profile-safe.
- Do not include private names, emails, account IDs, chat IDs, tokens, or calendar IDs.
- Prefer templates and placeholders over user-specific details.
- Keep external actions draft-first unless a workflow explicitly documents a safe autonomy lane.
- Keep live operational state out of skills; workspace templates own state shape.

## Skill authoring

Each skill must:

- start with YAML frontmatter at byte 0
- include `name` and `description`
- keep description under 1024 chars
- include `version`, `author`, `license`, and `metadata.hermes`
- use linked files under `references/`, `templates/`, `scripts/`, or `assets/`

Run:

```bash
python3 scripts/validate.py
```

## Pull requests

A good PR includes:

- why the change matters
- which skill/workspace file changed
- validation output
- any safety implications
