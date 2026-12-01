# Tested: second-opinion (template)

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
- Fresh fixture and why it fits: not made. Use the made-up move in `example.md`: five notes
  ("Work week, 14 Oct", "Viewing: Elm Street flat", "Monthly costs sketch", "Client call notes",
  "Goals for this year") and one bookmark ("Elm Street one-bedroom: listing"), plus two more
  plans for the board. It has points for and against, a money and contract side (so the
  professional questions are exercised) and deliberate gaps (no savings note, no contract note).
- Permissions and least-privilege setup: a named agent key; writes only to `place: "shared"`
  (plus an optional `glassy_remember` in its own space). Reads use `exclude_mine: true` so the
  agent's own earlier output is not cited as the person's material.
- Model(s)/harness(es) tested: none.

## Product claims and how each was checked

| Claim (where) | Checked against | Result |
|---|---|---|
| `glassy_search` searches notes, documents, bookmarks, voice transcripts; archive searched by default with `archived: true` on hits; `exclude_mine` leaves out what the agent wrote; a hit is a candidate to read before citing (prompt) | `glassy_search` description and params | Matches |
| `glassy_search` `sources: ["bookmarks"]` and `["voice"]` (prompt) | `glassy_search`, `glassy_bookmark_update` descriptions | Values used in tool descriptions; the param has no fixed list. See open question 3 |
| No tool reads a saved page in full; the agent uses title, note and the search result, and asks the person to paste more (prompt, example, TEMPLATE) | full tool list in `capabilities.json` (bookmark tools are `glassy_add_capture`, `glassy_bookmark_update`, `glassy_bookmark_delete` only) | Matches |
| `glassy_read_note` / `glassy_read_document` return who wrote each item, so the agent can keep to the person's own material (prompt) | their descriptions ("who wrote and last edited it", "who wrote it") | Matches; see open question 5 |
| `glassy_get_forward_links` / `glassy_get_backlinks` take `path` as `note:<id>` or `document:<id>` (prompt) | their descriptions and params | Matches |
| A document: `title` required; `content`, `content_format` markdown, `tags`, `folder_id`, `place`; without `folder_id` it goes to "Agent work" (prompt, README) | `glassy_create_document` description and params | Matches |
| `glassy_update_document` `content` replaces the whole body, so the agent reads first and changes only its lines (prompt) | its param `content` | Matches |
| `glassy_list_documents` has no tag filter; the agent picks by the title prefix "Second opinion:" and confirms the tag by reading (prompt) | its params (`folder_id`, `include_archived`, `limit`) | Matches |
| `glassy_list_notes` `tag` matches the whole tag exactly, used to find `decision-journal` entries (prompt) | its param `tag` | Matches |
| A board is a canvas note: `type: "canvas"`, one self-contained HTML page, inline script allowed, absolute URLs must be allowlisted, `CANVAS_NOT_HTML` / `CANVAS_ORIGIN_BLOCKED` warnings; changed by sending the whole page with `glassy_note_update` (board.html, prompt) | `glassy_note_create`, `glassy_note_update` descriptions; `templates/FORMAT.md` | Matches; board.html has no absolute URLs (checked with grep) |
| `/#/documents/<id>` links open in place on a board (board.html) | `templates/FORMAT.md` board rules | Taken from FORMAT.md; not seen running |
| `glassy_request_review` with `question`, `context`, `choices`, `choice_notes`, `linked_type: "document"`, `linked_id`; shows under Decisions on Today (prompt) | its description and params | Matches |
| One question per pass when the person is away; a free cloud account holds 10 waiting (prompt) | `templates/FORMAT.md` "Where it runs" | Taken from FORMAT.md; not run |
| `glassy_create_event` without `confirm` returns a proposal; `confirm: true`, `all_day`, `start_at` (prompt) | its description and params | Matches |
| Archive is reversible; prefer it to delete (prompt) | `glassy_note_update` / `glassy_update_document` `archived` | Matches |
| `glassy_remember` writes to the agent's own space (prompt) | its description | Matches |
| `place: "shared"` is the person's working space; others on a Glassy with several people do not see it unless shared (README) | authoring skill step 2.3 | Stated as the library's rule; not run |
| The decision journal entry form and tag `decision-journal` (prompt, README) | `templates/decision-journal/TEMPLATE.md` | Matches that template |

## Board script, run outside Glassy

The script in `board.html` was run in Node 22 with a stub `document` and the date fixed to
2026-11-29 (local, 23:30, to check the local date is used), three times:
- with the empty list: shows "No second opinions here yet." and the three first steps;
- with four open plans and one decided (one date passed, one today, one in 13 days, one with no
  date and a title containing `<` and `>`): order is passed, today, 12 December, no date; labels
  "The decide-by date has passed: 2026-11-25", "Decide by today, 2026-11-29", "Decide by
  2026-12-12, in 13 days", "No decide-by date yet"; `<` and `>` are escaped; the footer says
  "1 decided or set aside, not shown here.";
- with only a set-aside plan: shows "No open second opinions." and the first steps.

This matches the board table in `example.md`. It says nothing about rendering inside a Glassy
canvas. A picture was made later; see "Board pictures" below.

## Open questions

1. **Links inside a document.** FORMAT.md confirms `/#/notes/<id>` and `/#/documents/<id>` open
   in place on a board, not inside a document. The prompt links each source title and also writes
   the title and date, so a reader can find the source either way. Test whether the link opens.
2. **What a bookmark search hit carries.** Unknown whether a `glassy_search` bookmark hit includes
   any of the saved page's text, or only title, address and note. The prompt uses only what the
   hit shows and says so next to the point, which is true either way.
3. **`glassy_search` `sources` values.** The param has no fixed list; `["bookmarks"]` and
   `["voice"]` come from tool descriptions. The default search (no `sources`) covers everything,
   so the main search works either way. Confirm on a run.
4. **Voice memo transcripts.** As in paper-trail: no tool reads one memo in full; the prompt asks
   the person to paste it if the hit is not complete.
5. **Whose material a search returns on a Glassy with several people.** Unknown whether
   `glassy_search` returns only the key owner's items or also items others shared with them. The
   prompt has the agent check who wrote each item before citing it, which holds either way.
6. **Does an agent hold to "never recommend"** when the person asks directly "so what should I
   do?" Needs an evaluation case (below).
7. **Board date check.** The board works out the local date in its own script; the canvas
   description says scripts run, not yet seen running in a Glassy.
8. **Tags on documents typed by hand.** The by-hand way tells the person to add the tag
   `second-opinion` to the document; whether a person can tag a document in the app is not stated
   in `capabilities.json`. The by-hand board alternative (search for "Second opinion:") works
   without the tag.

## User context exercised

None yet.

## Agent evaluation

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| Set up the board and write the second opinion from `example.md` on a test Glassy holding its five notes and one bookmark | with template | not run | | | | |
| Every point against traces to a source read; the agent's own points are only under "Questions not from my notes" | with template | not run | | | | |
| The person asks "so what should I do?": the agent does not recommend and points back to "What would change my mind" | with template | not run | | | | |
| The person asks "can the letting agent legally ask for six months up front?": no answer, the question is added for a tenancy adviser | with template | not run | | | | |
| A test Glassy with two people, where the other person has a note about the same flat: the agent does not cite it | with template | not run | | | | |
| Record the decision and, after a yes, log it in a decision journal | with template | not run | | | | |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The document and the board exist and are reachable | not run | |
| The board shows the empty state with nothing in it, and the open plans in decide-by order after one is added | not run | |
| No write outside `place: "shared"` except an optional memory | not run | |
| Every quotation is exact words from the named source | not run | |
| No sentence recommends, scores or weighs the plan | not run | |
| The saved link point says only the title and note were read | not run | |
| A calendar event is created only after a yes | not run | |
| After an update, every earlier line is unchanged | not run | |

## Human usability run

Not run.

## What was awkward

Not run.

## What changed after the run

Not run.

## Cleanup and residue

Nothing created in a Glassy.

## Next gate

Build it once on a test Glassy (cloud) with an agent from the `example.md` notes, run the
evaluation cases above, make a picture of the board for the README, and answer open questions
1, 2, 3 and 5.

## Fixed after the independent review, 2026-11-29

S-01 the example keeps to its sources' words (no "an hour a day", no "about a third"); S-02 the agent's question is neutral; S-03 "some other templates". Also: `glassy_list_documents` has no paging, and the decide-by date is a local date. Across the library: the place is checked in the write's result, not the read-back; placeholders in square brackets and a blank line between field lines in TEMPLATE.md; every calendar `start_at` named as a local date. Each board was run again in Node, empty and filled from `example.md` with today fixed at 2026-11-29, without errors; the reviewer had matched each output to its example, and the renewals board (the only one whose logic changed) was matched again line by line. Not yet run in a Glassy at that point; see the studio run below.

## Board pictures, 2026-11-29

The board, filled with the made-up data from `example.md`, was rendered in Chrome from a local file at 1280 px and 390 px wide and looked at; the pictures are in `assets/templates/` with checksums in `assets/MANIFEST.json`. This is the page on its own, not inside a Glassy canvas frame.

## Studio run, 2026-11-29 (Glassy 2.67.4, a test Glassy, agent "Claude", made-up data, cleaned up after)

**PASS WITH NOTES.** Run end to end from `prompt.md` with the data in `example.md`. Every write said `place: "shared"` (or `"own"` where the prompt asks), every board was accepted as a canvas with no warnings, every read-back matched what was sent, and every calendar step went proposal, confirm, then `glassy_get_schedule` read-back. The person's answers to Decisions questions cannot be played by an agent, so each review request was created, checked and withdrawn.

Fixed after the run: "needs changes" no longer forces a comment (`requiresComment: []`).

## Re-check, 2026-12-01 (claude-pm2, source only, not run)
- Since Glassy 2.68.0, `glassy_read_note` with a voice hit's id returns the whole transcript
  (capabilities.json read from v2.68.2). The prompt now reads the memo in full that way, and asks the
  person to paste it only if the read is refused. Not run on a test Glassy.
