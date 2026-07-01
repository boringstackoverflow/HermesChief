# Meeting Notes Ingestion

Purpose: turn meeting notes, transcripts, summaries, and shared docs into live operational state so tasks and follow-ups do not die in documents.

## Canonical state files

- Policy: `~/.hermes/workspace/chief-of-staff/meeting-notes.md`
- Processed ledger: `~/.hermes/workspace/chief-of-staff/memory/meeting-notes-state.json`
- Task sink: `~/.hermes/workspace/chief-of-staff/tasks.md`
- Priority policy: `~/.hermes/workspace/chief-of-staff/priority-map.md`
- Action policy: `~/.hermes/workspace/chief-of-staff/auto-resolver.md`

## Source

Default source: Google Docs. Use the Hermes `google-workspace` skill to search/read Google Docs meeting notes. Use Drive search when needed to discover candidate Docs, then `$GAPI docs get DOC_ID` to read the note.

Customize the exact query/source in `tools.md`.

## Core rule

A note is not handled just because it was read. It is handled only after important outputs have been pushed into the operating system:

- principal tasks added or updated
- assistant tasks/follow-ups added or resolved
- decisions/commitments captured
- drafts prepared where needed
- relevant project/opportunity state updated or queued
- processed ledger updated

## What to extract

Look for explicit action items, implied follow-ups, deadlines, promises, introductions, docs/materials to share, scheduling next steps, user/customer/lead signals, consulting/sponsorship/partnership opportunities, product feedback, content ideas, and sensitive issues requiring principal review.

## Processing workflow

1. Read `priority-map.md`, `auto-resolver.md`, and `tasks.md`.
2. Search the configured meeting-note source.
3. Compare candidate notes against `memory/meeting-notes-state.json`.
4. For each unprocessed relevant note:
   - read the note text
   - extract principal tasks, assistant tasks, decisions, commitments, open questions, and opportunities
   - classify each item through `priority-map.md`
   - apply `auto-resolver.md`
   - update `tasks.md` with concrete follow-ups
   - prepare drafts/recommendations for external actions
   - record the note in the ledger only after extraction is complete
5. Stay silent if nothing useful changed; otherwise give a concise summary.

## Ledger format

```json
{
  "version": 1,
  "processed": [
    {
      "source": "google-docs",
      "docId": "optional external id",
      "title": "Meeting title",
      "processedAt": "YYYY-MM-DDTHH:MM:SS-07:00",
      "meetingDate": "YYYY-MM-DD",
      "status": "processed|skipped|needs-review",
      "summary": "short summary of extracted outputs"
    }
  ]
}
```
