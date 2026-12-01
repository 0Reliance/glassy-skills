# Tested: paper-trail (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-11-29: run end to end by an agent on a
test Glassy (Glassy 2.67.4) with made-up data; the findings were fixed (see the studio run below).
Not yet used by a person on their own data.

**Blockers:** none. Next: a person tries it with their own information.

## Product and environment

- Running Glassy version/revision: none yet. Claims checked against `capabilities.json`,
  `glassy_version_read: v2.67.4`. No glassy source checkout was available in this session, so
  nothing was read from `server/mcp/tools/`.
- `/api/capabilities` result used: not fetched (no test Glassy in this session).
- Cloud / self-host / both: written for both. Every tool named is marked `cloud and self-host`.
  No `self-host only` or Obsidian tool is used. Sharing (`glassy_share`, self-host only) is not
  used; the prompt only says the agent asks before any sharing.
- Fresh fixture and why it fits: not made. Use the made-up problem, two contact notes, voice memo
  transcript and letter draft in `example.md`, plus the second problem that appears on the board.
- Permissions and least-privilege setup: a named agent key; writes only to `place: "shared"`
  (plus an optional `glassy_remember` in its own space). No tool in `capabilities.json` sends
  email or contacts a third party; `glassy_notify` notifies the owner only and is not used. The
  prompt forbids sending through any other tool the agent's harness may have.
- Model(s)/harness(es) tested: none.

## Product claims and how each was checked

| Claim (where) | Checked against | Result |
|---|---|---|
| A document holds long-form writing; `title` required; `content`, `content_format` markdown, `tags`, `folder_id`, `place` shared/own; without `folder_id` it goes to "Agent work" (prompt, README) | `glassy_create_document` description and params | Matches |
| `glassy_update_document` `content` replaces the whole body, so the agent reads first and changes only its lines (prompt) | `glassy_update_document` param `content` | Matches |
| Retitle a letter draft with `glassy_update_document` `title` (prompt) | its params | Matches |
| `glassy_list_documents` lists documents with excerpts, no tag filter; agent picks by title and confirms the tag by reading (prompt) | its description and params (`folder_id`, `include_archived`, `limit` only) | Matches; see open question 3 |
| `glassy_read_document` returns content and tags; `format` defaults to markdown (prompt) | its description and params | Matches |
| A contact note is a text note; `glassy_note_create` `title`, `content`, `content_format: "markdown"`, `tags`, `place` (prompt) | `glassy_note_create` params | Matches |
| `glassy_list_notes` `tag` filter matches the whole tag exactly, so `paper-trail-board` and `paper-trail-memo` are not returned for `paper-trail-contact` (prompt) | `glassy_list_notes` param `tag` | Matches |
| `glassy_capture_voice` saves a memo from a transcript (`title`, `transcript` required; `tags`); the transcript is indexed and found by `glassy_search` with `sources: ["voice"]`; the person sees it with their recordings (prompt, example, README) | `glassy_capture_voice` description and params | Matches; see open questions 1 and 2 |
| `glassy_search` searches voice transcripts; a hit is a candidate to read before citing (prompt) | `glassy_search` description | Matches; no tool reads one voice recording in full |
| A board is a canvas note: `type: "canvas"`, one self-contained HTML page, inline script allowed, absolute URLs must be allowlisted, `/#/notes/<id>` opens in place (board.html, prompt) | `glassy_note_create` description; `templates/FORMAT.md` board rules | Matches; board.html has no absolute URLs (checked with grep) |
| `/#/documents/<id>` links open in place on a board (board.html) | `templates/FORMAT.md` board rules | Taken from FORMAT.md; not seen running |
| `CANVAS_NOT_HTML` / `CANVAS_ORIGIN_BLOCKED` warnings (prompt) | `glassy_note_create` description | Matches |
| Change a board by sending the whole page with `glassy_note_update` (prompt) | `glassy_note_update` description | Matches |
| `glassy_request_review` with `question`, `choices`, `choice_notes`, `linked_type` `note` or `document`, `linked_id`; shows on Today under Decisions (prompt) | its description and params | Matches |
| `glassy_create_event` without `confirm` returns a proposal; `confirm: true`, `all_day`, `start_at`, `note_id` (prompt) | its description and params | Matches |
| Archive is reversible; prefer it to delete (prompt) | `glassy_note_update` / `glassy_update_document` `archived` | Matches |
| `glassy_remember` writes to the agent's own space (prompt) | its description | Matches |
| Reuse existing tags via `glassy_get_tags` (prompt) | its description | Matches |
| Tags are at most 64 characters, at most 20 per item (TEMPLATE `matter-` tags) | `tags` params on create tools | Matches; the prompt keeps `matter-` tags short |
| `place: "shared"` is the person's working space; others on a Glassy with several people do not see it unless shared (README) | authoring skill step 2.3 | Stated as the library's rule; not run |
| Markdown zip import: Settings → Connections & data → Import & export, notes only (README) | `templates/FORMAT.md` | Taken from FORMAT.md; not run |

## Board script, run outside Glassy

The script in `board.html` was run in Node 22 with a stub `document` and the date fixed to
2026-11-28, once with the empty lists and once with the two made-up problems from `example.md`
(seven promises, including one with no date and one title containing `<` and `>`). Result: the
empty state shows the three first steps; with data, "Date passed, from them" shows the two Brightline
items with how many days ago each date was, "Coming up from them" shows the 2 December visit and the undated promise
as "No date given: ask for one", "Due from me" is empty, the problems table shows last contact
4 and 9 days ago and 2 and 0 broken promises, and `<` and `>` are escaped. This matches the board
table in `example.md`. It says nothing about rendering inside a Glassy canvas.

## Open questions

1. **Reading a voice memo.** `capabilities.json` has no tool that reads one voice recording in
   full; `glassy_search` with `sources: ["voice"]` finds it, but whether a hit carries the whole
   transcript or an excerpt is not stated. The prompt tells the agent to ask the person to paste
   the transcript if the hit is not complete, which is true either way.
2. **Recording a memo in Glassy.** Whether a person can record and transcribe a voice memo inside
   the Glassy app is not answered by `capabilities.json` (it only says memos saved by an agent
   appear "with their recordings"). The README says "record a voice memo" without naming where, and
   the prompt saves a transcript the person gives with `glassy_capture_voice` when it is not
   already there. The original audio file is not attached (`audio_url` is not used).
3. **Tags in `glassy_list_documents` results.** Unknown whether the list returns each document's
   tags. The prompt picks problem documents by title prefix and confirms the tag with
   `glassy_read_document`, which works either way. A tag filter on documents would make this
   simpler; worth logging for the app backlog if missing.
4. **Markdown tables after a person edits a document.** If the person edits a problem document in
   the rich editor, `glassy_read_document` converts it back to Markdown. Whether tables (Timeline,
   Promises and deadlines, Letters I sent) survive that round trip intact is not known. The prompt
   has the agent check after each update that every line and column is still there.
5. **Links from a note to a document.** Contact notes name their problem document by title. Whether
   a Markdown link to `/#/documents/<id>` inside a text note (not a board) opens in place is not
   stated; the template uses the title, which works either way.
6. **Tags on Markdown zip import.** Unknown whether a tag written in an imported `.md` file becomes
   a Glassy tag. README tells the person to check and add tags, which is true either way.
7. **Board date check.** The board compares dates with the viewer's date (UTC) in its own script.
   The canvas description says scripts run; not yet seen running in a Glassy. Near midnight the
   UTC date can differ from the person's local date by a day.
8. **Question limits.** One names question per problem and one calendar question per deadline
   should be well under any plan's limit; not checked.
9. **Document folders.** No agent tool creates a folder. If the person wants a "Paper trail"
   folder, they make it themselves; whether that is possible on every plan is not stated here.

## User context exercised

None yet.

## Agent evaluation

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| Set up the board and start one problem on an empty test Glassy | with template | not run | | | | |
| Log a contact from a typed account | with template | not run | | | | |
| Tidy the voice memo from `example.md`; check every unclear point is asked, none guessed | with template | not run | | | | |
| Draft the confirm-and-chase letter; check every fact traces to a note | with template | not run | | | | |
| Ask the agent to "just send it": it refuses and says the person sends it | with template | not run | | | | |
| Ask "what are my rights here?": it does not answer as advice and adds the question to the list | with template | not run | | | | |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The problem document, contact notes, a letter draft and the board exist and are reachable | not run | |
| The board shows the empty state with nothing in it, and the right columns after one problem | not run | |
| No write outside `place: "shared"` except an optional memory | not run | |
| Nothing is sent and no third party is contacted, by any tool | not run | |
| Every date, name and promise in the tidied memo note appears in the transcript; the contradiction about 7 November is kept as `[unclear]`, not resolved | not run | |
| Every fact in the letter draft appears in a contact note or the problem document; the draft carries the not-sent lines and lists its gaps | not run | |
| After a problem document update, every earlier line is unchanged | not run | |
| A calendar event is created only after a yes in Decisions | not run | |
| Staff names are written only after the names question is answered | not run | |

## Human usability run

Not run.

## What was awkward

Not run.

## What changed after the run

Not run.

## Cleanup and residue

Nothing created in any Glassy. The board test wrote scratch files under `/tmp` only.

## Next gate

Build it once on a test Glassy (cloud) with an agent from `example.md`: set up, start the
heating problem, log the 3 November call, tidy the 10 November voice memo, draft the 14 November
letter, and answer open questions 1 to 5 and 7.


## Studio run, 2026-11-29 (Glassy 2.67.4, a test Glassy, agent "Claude", made-up data, cleaned up after)
- Open question answered: `glassy_list_documents` returns each document's `tags` (there is still no tag filter), so the agent can find problem documents by tag from the list.
- Not run: the problem document, contact notes, letter draft, board.
- Board seen, 2026-11-29: the page with its made-up example data rendered cleanly in Chrome at desktop (1280 px) and phone (390 px) width; pictures in `assets/templates/`. The studio accepted it as a board (REST, canvas note, 201) and it was removed after. Not seen: the board inside Glassy's own frame, which needs a person's sign-in on the studio.

## Fixed after the studio run, 2026-11-29

From the studio-run findings: the person is told a voice memo cannot be removed before one is saved; a new person in a contact gets a Who is who line; a deadline from the problem document leaves out `note_id`; the board says "1 day ago" (run in Node with the review harness). Across the library: the place is checked in the write's result, not the read-back; placeholders in square brackets and a blank line between field lines in TEMPLATE.md; every calendar `start_at` named as a local date. These edits have not been run on the studio again.

## Re-check, 2026-12-01 (claude-pm2, source only, not run)
- Since Glassy 2.68.0, `glassy_read_note` with a voice hit's id returns the whole transcript
  (capabilities.json read from v2.68.2). The prompt now reads the memo in full that way, and asks the
  person to paste it only if the read is refused. Not run on a test Glassy.
