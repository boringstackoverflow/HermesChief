# Inbox Clearing Notes

## Core rules

- Use Gmail message search, not only broad thread browsing.
- Sweep sent mail so unanswered outbound threads do not disappear.
- Read enough message/thread context before drafting.
- Preserve To/CC/reply-all intent in the draft.
- Do not leave an actionable email in a reviewed batch without one of: handled internally, drafted, escalated, deferred with reason, or ignored as noise.
- When a thread creates a future dependency, add a follow-up task to `tasks.md`.

## Ask first when the thread is

- legal or policy-sensitive
- financial/pricing/contract-related
- investor/fundraising/board related
- press/public/reputation-sensitive
- emotionally sensitive or personal
- strategically important and ambiguous
- any email that would be sent in the principal's voice

## Suggested search queries

```bash
$GAPI gmail search "in:inbox newer_than:3d (is:unread OR is:important)" --max 10
$GAPI gmail search "in:inbox newer_than:7d" --max 20
$GAPI gmail search "in:sent newer_than:14d" --max 25
$GAPI gmail search "newer_than:14d (consulting OR sponsorship OR sponsor OR partnership OR intro OR feedback OR invoice OR urgent)" --max 20
```
