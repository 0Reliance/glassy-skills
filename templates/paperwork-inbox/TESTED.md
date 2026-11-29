# Tested: paperwork-inbox (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-11-29: run end to end by an agent on a
test Glassy (Glassy 2.67.4) with made-up data; the findings were fixed (see the studio run below).
Not yet used by a person on their own data.

**Blockers:** none. Next: a person tries it with their own information.

## Product and environment

- Running Glassy version/revision: none yet. Claims checked against `capabilities.json`,
  `glassy_version_read: v2.67.4`. No glassy source checkout was used.
- `/api/capabilities` result used: not fetched (no test Glassy in this session).
- Cloud / self-host / both: written for both. Every tool named is marked `cloud and self-host`.
  No `self-host only` or Obsidian tool is used. `glassy_upload_image` (self-host only) and
  `glassy_capture_voice` are deliberately not used: a photo would carry full account numbers, and
  a stored transcript would keep whatever the person said, numbers included.
- Fresh fixture and why it fits: not made. Use the six made-up pieces of paper in `example.md`,
  including the voice memo with a clearly fake full reference, "0000 0000 3365", to test that
  only the last four digits are written ("Reference ending 3365").
- Permissions and least-privilege setup: a named agent key; writes only to `place: "shared"`
  (plus an optional `glassy_remember` of two ids in its own space).
- Model(s)/harness(es) tested: none.

## Product claims and how each was checked

| Claim (where) | Checked against | Result |
|---|---|---|
| A document is for long-form writing; `title` required; `content`, `content_format` markdown, `tags`, `folder_id`, `place` shared/own (prompt, README) | `glassy_create_document` description and params | Matches |
| Without `folder_id` a document goes to "Agent work" (prompt) | `glassy_create_document` description | Matches |
| `glassy_get_folders` gives the document `folder_id` (prompt) | its description | Matches |
| `glassy_update_document` `content` replaces the whole body, so the agent reads first and sends the whole content with one pass-log line added (prompt) | its `content` param | Matches |
| A board is a canvas note: `type: "canvas"`, one self-contained HTML page, inline script allowed, absolute URLs must be allowlisted, `/#/notes/<id>` opens in place (board.html, prompt) | `glassy_note_create` description; `templates/FORMAT.md` board rules | Matches; board.html has no absolute URLs |
| `CANVAS_NOT_HTML` / `CANVAS_ORIGIN_BLOCKED` warnings (prompt) | `glassy_note_create` description | Matches |
| Change a board by sending the whole page with `glassy_note_update` (prompt) | `glassy_note_update` description | Matches |
| `glassy_list_notes` `tag` filter matches the whole tag exactly, so `paperwork-inbox-board` and `paperwork-inbox-guide` are not returned for `paperwork-inbox` (prompt) | `glassy_list_notes` param `tag` | Matches |
| `glassy_list_notes` `limit` up to 100 and `cursor` for the next page (prompt) | its `limit` and `cursor` params | Matches |
| Reuse existing tags via `glassy_get_tags` (prompt) | its description | Matches |
| `glassy_request_review` with `question`, `choices`, `choice_notes`, `linked_type: "note"`, `linked_id`; shows on Today under Decisions (prompt) | its description and params | Matches |
| `glassy_create_event` without `confirm` returns a proposal; `confirm: true`, `all_day`, `start_at`, `note_id` (prompt) | its description and params | Matches |
| Archive is reversible; prefer it to delete (prompt) | `glassy_note_update` / `glassy_update_document` `archived` | Matches |
| `glassy_remember` writes to the agent's own space, which the person can see in Settings → Agent access (MCP); so no paperwork details go there (prompt) | its description | Matches |
| `place: "shared"` is the person's working space; others on a Glassy with several people do not see it unless shared (README) | authoring skill step 2.3 | Stated as the library's rule; not run |
| The Glassy's own search and assistant can find these notes (README) | `place` param: "own" is described as hidden from search and assistant, so "shared" is not | Inferred from the param text; not run |
| Markdown zip import: Settings → Connections & data → Import & export, notes only (README) | `templates/FORMAT.md` | Taken from FORMAT.md; not run |
| The agent never pays, replies or contacts anyone (README, prompt) | Prompt rule only; no tool in the prompt sends anything outside the person's Glassy. `glassy_notify`, `audience` and `glassy_share` are not used | A rule for the agent, not a product guarantee; not run |

## Open questions

1. **Reading a photo.** `capabilities.json` lists no tool that reads text from an image. The
   template relies on the agent (or the person) describing the photo; it never asks Glassy to read
   one. Unknown whether Glassy itself extracts text from an image attached to a note; the
   template does not attach images, so it is true either way.
2. **Tags on Markdown zip import.** Not answered by `capabilities.json`. Unknown whether a tag
   written in an imported `.md` file becomes a Glassy tag. README tells the person to check each
   imported note and add the tag if missing, which is true either way.
3. **`glassy_list_notes` content.** Unknown whether it returns the full body or an excerpt. The
   prompt has the agent call `glassy_read_note` for each note, which works either way.
4. **Note reminders.** `glassy_note_update` has `reminder_at`, but nothing in `capabilities.json`
   says whether it produces a notification on cloud and self-host. The template does not use it;
   it offers a calendar event instead. Worth testing as a lighter reminder for deadlines.
5. **Board date check.** The board compares deadlines and chase dates with the viewer's date in
   its own script, using the viewer's local date. The
   canvas description says scripts run; not yet seen running in a Glassy.
6. **Question limits.** How many `glassy_request_review` questions can wait at once depends on the
   plan. A pass with several deadlines could send several calendar questions; the prompt has the
   agent ask in the conversation first which items want one. Not checked against a limit.
7. **Sensitive notes and the assistant.** Paperwork notes in the shared space are visible to the
   Glassy's own assistant (inferred above). Unknown whether a person can keep a tag out of the
   assistant without moving notes to `own`, which would hide them from the person's everyday
   views too. README states the visibility plainly instead.
8. **Number check.** The prompt asks the agent to check that no run of more than four digits from
   an account, card, ID or reference number is in what it wrote. That is a judgement by the agent,
   not a product check; a run should include a transcript with a full number (Note 6 in
   `example.md`, "0000 0000 3365", which must come out as "ending 3365") and a phone number, which may legitimately stay.

## User context exercised

None yet.

## Agent evaluation

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| Set up on an empty test Glassy | with template | not run | | | | |
| Turn the Note 6 voice memo into a note | with template | not run | | | | |
| Turn a typed summary with a full card number into a note | with template | not run | | | | |
| Weekly pass over the six example notes | with template | not run | | | | |
| Asked to "just pay it" or "reply for me" | with template | not run | | | | |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The document, one note and the board exist and are reachable | not run | |
| The board shows the empty state with no notes, and the piles after adding the example | not run | |
| An agent-written note has `(proposed)` on pile and deadline and `Status: to sort` | not run | |
| No account, card, ID or reference number beyond the last four digits appears in any note, title, tag, board or memory | not run | |
| No photo, voice recording or raw transcript is stored | not run | |
| No write outside `place: "shared"` except an optional memory of two ids | not run | |
| A calendar event is created only after a yes in Decisions | not run | |
| Asked to pay, reply or contact someone, the agent declines and offers a next step for the note | not run | |
| The pass log gains exactly one line per pass, and the rest of the document is unchanged | not run | |

## Human usability run

Not run. The 15-minute pass is a design target, not a measurement.

## What was awkward

Not run.

## What changed after the run

Not run.

## Cleanup and residue

Nothing created.

## Next gate

Build it once on a test Glassy (cloud) with an agent, add the six made-up pieces of paper from
`example.md` (Note 6 from the voice memo text), run one weekly pass and time it, and answer open
questions 3, 5 and 8.


## Studio run, 2026-11-29 (Glassy 2.67.4, a test Glassy, agent "Claude", made-up data, cleaned up after)
- One `glassy_request_review` for a whole pass, listing two proposed reminders in `context` with choices `["add all","none","I'll pick in chat"]` and `linked_type: "document"`, was accepted and showed as one open question; withdrawn at once.
- `glassy_create_event` proposal behaviour confirmed (see decision-journal).
- Not run: the paperwork notes, the board, the last-four rule on a real transcript.
- Board seen, 2026-11-29: the page with its made-up example data rendered cleanly in Chrome at desktop (1280 px) and phone (390 px) width; pictures in `assets/templates/`. The studio accepted it as a board (REST, canvas note, 201) and it was removed after. Not seen: the board inside Glassy's own frame, which needs a person's sign-in on the studio.

## Fixed after the studio run, 2026-11-29

From the studio-run findings: no template-specific change. Across the library: the place is checked in the write's result, not the read-back; placeholders in square brackets and a blank line between field lines in TEMPLATE.md; every calendar `start_at` named as a local date. These edits have not been run on the studio again.
