# AGENTS.md — HermesChief

This repo is a public Hermes Agent skill/workspace pack.

Rules:

- Never commit private user data, chat IDs, email addresses, OAuth tokens, calendar IDs, or live task state from a real install.
- Use placeholders like `{{OWNER_NAME}}`, `{{ASSISTANT_NAME}}`, `{{TIMEZONE}}`, and `{{PRIMARY_DELIVERY_TARGETS}}` in public templates.
- Keep skills generic and reusable; put install-specific details in `templates/workspace/chief-of-staff/tools.md`.
- Run `python3 scripts/validate.py` before declaring work done.
- Do not create a GitHub remote or publish without explicit user approval.
