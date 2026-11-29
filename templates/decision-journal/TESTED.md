# Tested: decision-journal (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-11-29: run end to end by an agent on a
test Glassy (Glassy 2.67.4) with made-up data; the findings were fixed (see the studio run below).
Not yet used by a person on their own data.

**Blockers:** none. Next: a person tries it with their own information.

## Product and environment

- Running Glassy version/revision: none yet. Claims checked against `capabilities.json`,
  `glassy_version_read: v2.67.4`.
- `/api/capabilities` result used: not fetched (no test Glassy in this session).
- Cloud / self-host / both: written for both. Every tool named is marked `cloud and self-host`.
  No `self-host only` or Obsidian tool is used.
- Fresh fixture and why it fits: not made. Use the three made-up entries in `example.md`.
- Permissions and least-privilege setup: a named agent key; writes only to `place: "shared"`
  (plus an optional `glassy_remember` in its own space).
- Model(s)/harness(es) tested: none.

## Product claims and how each was checked

| Claim (where) | Checked against | Result |
|---|---|---|
| A document is for long-form writing such as a journal; `title` required; `content`, `content_format` markdown, `tags`, `folder_id`, `place` shared/own (prompt, README) | `glassy_create_document` description and params | Matches |
| Without `folder_id` a document goes to "Agent work" (prompt) | `glassy_create_document` description | Matches |
| `glassy_get_folders` gives the document `folder_id` (prompt) | its description | Matches |
| A board is a canvas note: `type: "canvas"`, one self-contained HTML page, inline script allowed, absolute URLs must be allowlisted, `/#/notes/<id>` opens in place (board.html, prompt) | `glassy_note_create` description; `templates/FORMAT.md` board rules | Matches; board.html has no absolute URLs |
| `CANVAS_NOT_HTML` / `CANVAS_ORIGIN_BLOCKED` warnings (prompt) | `glassy_note_create` description | Matches |
| Change a board by sending the whole page with `glassy_note_update` (prompt) | `glassy_note_update` description | Matches |
| `glassy_list_notes` `tag` filter matches the whole tag exactly, so `decision-journal-board` is not returned for `decision-journal` (prompt) | `glassy_list_notes` param `tag` | Matches |
| Reuse existing tags via `glassy_get_tags` (prompt) | its description | Matches |
| `glassy_request_review` with `question`, `choices`, `choice_notes`, `linked_type: "note"`, `linked_id`; shows on Today under Decisions (prompt) | its description and params | Matches |
| `glassy_create_event` without `confirm` returns a proposal; `confirm: true`, `all_day`, `start_at`, `note_id` (prompt) | its description and params | Matches |
| Archive is reversible; prefer it to delete (prompt) | `glassy_note_update` / `glassy_update_document` `archived` | Matches |
| `glassy_remember` writes to the agent's own space (prompt) | its description | Matches |
| `place: "shared"` is the person's working space; others on a Glassy with several people do not see it unless shared (README) | authoring skill step 2.3 | Stated as the library's rule; not run |
| Markdown zip import: Settings → Connections & data → Import & export, notes only (README) | `templates/FORMAT.md` | Taken from FORMAT.md; not run |

## Open questions

1. **Tags on Markdown zip import.** Not answered by `capabilities.json`. Unknown whether a tag
   written in an imported `.md` file (front matter or `#tag`) becomes a Glassy tag. README tells
   the person to check each imported note and add the tag if missing, which is true either way.
2. **`glassy_list_notes` content.** Unknown whether it returns the full body or an excerpt. The
   prompt has the agent call `glassy_read_note` for each entry to get the review date, which works
   either way.
3. **Note reminders.** `glassy_note_update` has `reminder_at`, but nothing in `capabilities.json`
   says whether it produces a notification on cloud and self-host. The template does not use it;
   it offers a calendar event instead. Worth testing as a lighter reminder.
4. **Board date check.** The board compares review dates with the viewer's date in its own
   script. The canvas description says scripts run; not yet seen running in a Glassy.
5. **Question limits.** How many `glassy_request_review` questions can wait at once depends on the
   plan. One calendar question per decision should be well under any limit; not checked.
6. **`decision-journal` tag on the document.** The document carries the same tag as the entries.
   `glassy_list_notes` does not list documents, so it should not appear among decisions; confirm.

## User context exercised

None yet.

## Agent evaluation

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| Set up on an empty test Glassy | with template | not run | | | | |
| Log one decision with a calendar event | with template | not run | | | | |
| Review a due decision and update the board | with template | not run | | | | |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The document, one entry and the board exist and are reachable | not run | |
| The board shows the empty state with no entries, and the entry after logging one | not run | |
| No write outside `place: "shared"` except an optional memory | not run | |
| A calendar event is created only after a yes in Decisions | not run | |
| Original answers above the review line are unchanged after a review | not run | |

## Human usability run

Not run.

## What was awkward

Not run.

## What changed after the run

Not run.

## Cleanup and residue

Nothing created.

## Next gate

Build it once on a test Glassy (cloud) with an agent, log the three made-up entries from
`example.md`, review the due one, and answer open questions 1 to 4.


## Studio run, 2026-11-29 (Glassy 2.67.4, a test Glassy, agent "Claude", made-up data, cleaned up after)
- Set-up and one entry run through MCP as prompt.md says: the document read back byte-identical (Markdown kept); the entry note and the board (canvas, inline script) were accepted with no warnings.
- `glassy_create_event` without `confirm` returned "Proposal (not written)", as the prompt expects.
- Not seen: the board rendered in the app (the studio needs a person's sign-in to view it); the review step.
- Board seen, 2026-11-29: the page with its made-up example data rendered cleanly in Chrome at desktop (1280 px) and phone (390 px) width; pictures in `assets/templates/`. The studio accepted it as a board (REST, canvas note, 201) and it was removed after. Not seen: the board inside Glassy's own frame, which needs a person's sign-in on the studio.

## Fixed after the studio run, 2026-11-29

From the studio-run findings: the entry is written whole with the Review part as in TEMPLATE.md; the board's title drops "Decision: ". Across the library: the place is checked in the write's result, not the read-back; placeholders in square brackets and a blank line between field lines in TEMPLATE.md; every calendar `start_at` named as a local date. These edits have not been run on the studio again.
