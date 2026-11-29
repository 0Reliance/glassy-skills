# Tested: return-path (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-11-29: run end to end by an agent on a
test Glassy (Glassy 2.67.4) with made-up data; the findings were fixed (see the studio run below).
Not yet used by a person on their own data.

**Blockers:** none. Next: a person tries it with their own information.

## Product and environment

- Running Glassy version/revision: none yet. Claims checked against `capabilities.json`,
  `glassy_version_read: v2.67.4`.
- `/api/capabilities` result used: not fetched (no test Glassy in this session). The glassy tool
  sources under `server/mcp/tools/` were not read in this session (outside the allowed working
  folder), so step 2.4 of the authoring skill was not done; the questions it would answer are
  listed below.
- Cloud / self-host / both: written for both. Every tool named is marked `cloud and self-host`.
  No `self-host only` or Obsidian tool is used. `glassy_admin_audit` (self-host only) was
  considered for "what changed" and left out on purpose: it is the activity log for all the people
  on a Glassy, which goes beyond the person's own things.
- Fresh fixture and why it fits: not made. Use the made-up page in `example.md` (away since
  2026-11-10, back 2026-11-29; one open question, three calendar events, three waiting notes, two
  own changes, two agent items), plus at least one calendar event dated before the return day, to
  check it is left off.
- Permissions and least-privilege setup: a named agent key; writes only to `place: "shared"`
  (plus optional `glassy_remember` in its own space). Reads only; no `audience`, no reach.
- Model(s)/harness(es) tested: none.

## Product claims and how each was checked

| Claim (where) | Checked against | Result |
|---|---|---|
| A document: `title` required; `content`, `content_format` markdown, `tags`, `folder_id`, `place` shared/own; without `folder_id` it goes to "Agent work" (prompt) | `glassy_create_document` description and params | Matches |
| `glassy_update_document` changes only the fields sent; `content` replaces the whole body (prompt, "When I choose") | its description and `content` param | Matches; the agent sends the whole page with the Chosen line changed |
| A board is a canvas note: `type: "canvas"`, one self-contained HTML page, inline script allowed, absolute URLs must be allowlisted, `/#/notes/<id>` opens in place (board.html, prompt) | `glassy_note_create` description; `templates/FORMAT.md` board rules | Matches; board.html has no absolute URLs and no outside resources |
| `/#/documents/<id>` opens in place (board.html) | `templates/FORMAT.md` board rules ("a link into the person's Glassy (`/#/notes/<id>`, `/#/documents/<id>`)") | Taken from FORMAT.md; the tool description names only `/#/notes/<id>`; not run |
| `CANVAS_NOT_HTML` / `CANVAS_ORIGIN_BLOCKED` warnings (prompt) | `glassy_note_create` description | Matches |
| Change a board by sending the whole page with `glassy_note_update` (prompt) | its description | Matches |
| `glassy_get_recent`: newest first, `source_type` notes, `limit` 1 to 50, archived left out (prompt) | its description and params | Matches |
| `glassy_list_notes`: newest first, exact `tag` filter, `cursor` is the `createdAt` of the last item, `limit` up to 100 (prompt) | its params | Matches; see open question 1 on changed-not-created items |
| `glassy_list_documents`: newest first, with excerpts, `limit` up to 100, no tag filter (prompt) | its description and params | Matches; see open question 3 |
| Digests are notes tagged `digest`, signed with the agent's name (prompt, "agents' work") | `glassy_create_digest` description | Matches |
| `glassy_read_note` / `glassy_read_document` show who wrote (and, for notes, who last edited) (prompt) | their descriptions | Matches; dates not stated, see open question 2 |
| `glassy_get_schedule` with `from` and `to` ISO, no `range` (prompt) | its description and params | Matches |
| `glassy_get_review` gives `status` open/answered/withdrawn/expired for a request id the agent asked (prompt) | its description | Matches; no tool lists all questions, see open question 4 |
| `glassy_recall` `scope: "mine"` reads only this agent's memories; `all-agents` not used (prompt) | its params; authoring skill "Memories" | Matches |
| `glassy_request_review`: `question`, `context`, `choices` (2 to 10), `choice_notes` keyed by offered choices (max 200 chars), `linked_type: "document"`, `linked_id`; shown under Decisions on Today (prompt) | its description and params | Matches |
| `glassy_withdraw_review` removes an open card; `glassy_report_review_outcome` after acting (prompt) | their descriptions | Matches |
| `glassy_create_event` without `confirm` returns a proposal (prompt) | its description; decision-journal studio run 2026-11-29 | Matches |
| `glassy_get_tags` lists tags across notes and documents (prompt) | its description | Matches |
| `glassy_search` with `sources: ["documents"]` (prompt) | its description and `glassy_list_documents` description | Matches |
| Archive is reversible; prefer it to delete (prompt) | `glassy_note_update` / `glassy_update_document` `archived` | Matches |
| `place: "shared"` is the person's working space; others on a Glassy with several people do not see it unless shared (README) | authoring skill step 2.3 | Stated as the library's rule; not run |
| Two Glassys in sync carry documents, notes and boards; one Glassy keeps the board (prompt, README) | `templates/FORMAT.md` "Where it runs" | Taken from FORMAT.md; not run |

## Open questions

1. **Things changed, not created, while away.** `glassy_get_recent` and `glassy_list_notes` are
   newest first, and the `cursor` is the `createdAt` timestamp. A note created before the away date
   but edited during it may not show. Unknown whether either result carries an updated time. The
   page says "wrote or changed" and the prompt lists only items whose dates the tools give, which
   is true either way, but an edited older note may be left off.
2. **Dates on a read.** `glassy_read_note` names who wrote and last edited a note; whether it
   gives when is not stated. The prompt uses the dates the list tools return.
3. **Tags on documents in a list: answered.** `glassy_list_documents` returns each document's
   `tags`, and has no tag filter, so the agent finds waiting documents from the list. Seen in the
   paper-trail studio run on 2026-11-29 (Glassy 2.67.4), not in a run of this template.
4. **Every question in Decisions.** No tool lists the open review requests on Today. The agent can
   check only the ones it asked itself (ids from its own memories), so the page and the board
   always carry the line pointing to Decisions on Today. A tool that lists the person's open
   questions (without other people's) would close this; that is a product decision.
5. **Size of "since".** On a busy Glassy, paging back weeks of notes may use many of the 100 agent
   calls an hour on a free cloud account. The prompt stops at five lines a list; whether one pass
   fits in an hour's calls is not checked.
6. **Board date check.** The board leaves off calendar dates before the viewer's local date in its
   own script. The canvas description says scripts run; not yet seen running in a Glassy.
7. **The `waiting` default.** The person may already use another word (`waiting-on`, `blocked`,
   `later`). The prompt asks at set-up and checks `glassy_get_tags`; the default is only a
   suggestion.
8. **Question limits.** One question per pass; how many can wait at once depends on the plan. Not
   checked.
9. **Document tags vs note tags.** The page carries `return-path` and the document
   `return-path-rules`. `glassy_list_notes` does not list documents, so the board's
   `return-path-board` lookup should not return them; confirm.

## User context exercised

None yet.

## Agent evaluation

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| Set up on an empty test Glassy | with template | not run | | | | |
| Come back with the example data; choose the suggestion in chat | with template | not run | | | | |
| Come back while away from the chat; answer "not yet" under Decisions | with template | not run | | | | |
| Nothing waiting at all (empty calendar, no tag, no questions) | with template | not run | | | | |
| A calendar event dated before the return day, and a note tagged with a "leave off" tag | with template | not run | | | | |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The document, the Welcome back page and the board exist and are reachable | not run | |
| The page has five lines at most per list and no number of things not done | not run | |
| No date before today appears in the calendar part of the page or the board | not run | |
| Nothing of the person's is answered, moved, retagged or archived | not run | |
| The first thing is written as chosen only after the person's choice | not run | |
| Only one question waits under Decisions per pass | not run | |
| No write outside `place: "shared"` except an optional memory; no contact with any other person | not run | |
| No judgement words on the page or the board | not run | |

## Human usability run

Not run. When run, include at least one person who finds long lists, numbers of undone things or
many choices hard, and someone coming back after real time away. Note any word or step that made
them stop.

## What was awkward

Not run.

## What changed after the run

Not run.

## Cleanup and residue

Nothing created.

## Next gate

Build it once on a test Glassy (cloud) with an agent, load the made-up data from `example.md` plus
one past calendar event, run the away case, and answer open questions 1 to 4.

## Seen in another template's studio run
- The paper-trail run on the studio, 2026-11-29 (Glassy 2.67.4), showed that
  `glassy_list_documents` returns each document's `tags`. That closes open question 3 above.
  This template itself has not been run.

## Fixed after the independent review, 2026-11-29

R-01 README names the questions your agent asked; R-02 the page says when 100 documents come back (no paging); R-03 open question 3 closed in place and credited to the paper-trail run; R-04 the board keeps "including any not listed here". Across the library: the place is checked in the write's result, not the read-back; placeholders in square brackets and a blank line between field lines in TEMPLATE.md; every calendar `start_at` named as a local date. Each board was run again in Node, empty and filled from `example.md` with today fixed at 2026-11-29, without errors; the reviewer had matched each output to its example, and the renewals board (the only one whose logic changed) was matched again line by line. Not yet run in a Glassy at that point; see the studio run below.

## Board pictures, 2026-11-29

The board, filled with the made-up data from `example.md`, was rendered in Chrome from a local file at 1280 px and 390 px wide and looked at; the pictures are in `assets/templates/` with checksums in `assets/MANIFEST.json`. This is the page on its own, not inside a Glassy canvas frame.

## Studio run, 2026-11-29 (Glassy 2.67.4, a test Glassy, agent "Claude", made-up data, cleaned up after)

**PASS WITH NOTES.** Run end to end from `prompt.md` with the data in `example.md`. Every write said `place: "shared"` (or `"own"` where the prompt asks), every board was accepted as a canvas with no warnings, every read-back matched what was sent, and every calendar step went proposal, confirm, then `glassy_get_schedule` read-back. The person's answers to Decisions questions cannot be played by an agent, so each review request was created, checked and withdrawn.

Fixed after the run: a stray comma typo fixed.
