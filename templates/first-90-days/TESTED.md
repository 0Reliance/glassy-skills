# Tested: first-90-days (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-11-29: run end to end by an agent on a
test Glassy (Glassy 2.67.4) with made-up data; the findings were fixed (see the studio run below).
Not yet used by a person on their own data.

**Blockers:** none. Next: a person tries it with their own information.

## Product and environment

- Running Glassy version/revision: none yet. Claims checked against `capabilities.json`,
  `glassy_version_read: v2.67.4`.
- `/api/capabilities` result used: not fetched (no test Glassy, no glassy checkout, no network in
  this session).
- Cloud / self-host / both: written for both. Every tool named is marked `cloud and self-host`.
  No `self-host only` or Obsidian tool is used. `glassy_share`, `glassy_assign`, `glassy_notify`
  to others and the `audience` / `for` parameters were left out on purpose: the agent never
  contacts anyone.
- Fresh fixture and why it fits: not made. Use the made-up repair café start in `example.md`
  (day 1 2026-11-02, two conversation notes, one from a voice memo, one promise past its date,
  one with a worked-out date).
- Permissions and least-privilege setup: a named agent key; writes only to `place: "shared"`
  (plus an optional `glassy_remember` in its own space).
- Model(s)/harness(es) tested: none.

## Board script, run outside Glassy

`board.html`'s script was run in Node 22 with a stubbed page and a fixed clock (2026-11-29, local
time), not in a browser and not in Glassy's frame:
- empty lists: shows the "Nothing here yet" start steps;
- the example data: day 28 of 90, stage 2, "Stage 3 starts 2026-12-17 (day 46)", the promise
  dated 2026-11-28 shows "due 2026-11-28, the date has passed", no-date promises sort last, HTML
  in a question is escaped;
- edges: day 1, day 14, day 45, day 90, day 91 ("Past the first 90 days"), and a day 1 six days
  ahead ("Starts in 6 days");
- with `TZ=America/New_York` across a daylight-saving change: day 90 and day 91 still correct.
- No absolute URLs in the page.

## Product claims and how each was checked

| Claim (where) | Checked against | Result |
|---|---|---|
| A document: `title` required; `content`, `content_format` markdown, `tags`, `folder_id`, `place` shared/own; without `folder_id` it goes to "Agent work" (prompt, README) | `glassy_create_document` description and params | Matches |
| `glassy_update_document` `content` replaces the whole body (prompt) | its `content` param | Matches |
| `glassy_list_documents` has no tag filter, so the prompt finds the document by title or saved id (prompt) | its params (`folder_id`, `include_archived`, `limit`) | Matches |
| `glassy_get_folders` gives a `folder_id` (prompt) | its description | Matches |
| A note: `title`, `content`, `content_format: "markdown"`, `tags`, `place: "shared"` default (prompt) | `glassy_note_create` params | Matches |
| A board is a canvas note: `type: "canvas"`, one self-contained HTML page, inline script allowed, absolute URLs must be allowlisted, `/#/notes/<id>` opens in place (board.html, prompt) | `glassy_note_create` description; `templates/FORMAT.md` board rules | Matches; board.html has no absolute URLs |
| `/#/documents/<id>` opens in place (board.html) | `templates/FORMAT.md` board rules | Taken from FORMAT.md; not seen |
| `CANVAS_NOT_HTML` / `CANVAS_ORIGIN_BLOCKED` warnings (prompt) | `glassy_note_create` description | Matches |
| Change a board by sending the whole page with `glassy_note_update` (prompt) | `glassy_note_update` description | Matches |
| `glassy_list_notes` `tag` matches the whole tag exactly, so `first-90-days-board` is not returned for `first-90-days-conversation` (prompt) | `glassy_list_notes` param `tag` | Matches |
| A voice memo's transcript is found with `glassy_search` `sources: ["voice"]`; a hit carries only the start of it (prompt) | `glassy_capture_voice` and `glassy_search` descriptions; overwhelm-triage studio run 2026-11-29 (about 300 characters) | Matches; the prompt asks the person to paste the rest |
| `glassy_request_review`: `question`, `context`, `choices`, `choice_notes` (keys must be offered choices, max 200 chars), `linked_type: "document"`, `linked_id`; shown under Decisions on Today (prompt) | its description and params | Matches |
| "I'll change them" needs a comment to answer (prompt) | `requiresComment` default: choices matching /change\|reject\|revise/i | Matches by the default; not run |
| `glassy_report_review_outcome` after acting on an answer (prompt) | its description | Matches |
| `glassy_create_event` without `confirm` returns a proposal; `title`, `start_at`, `all_day`, `confirm: true` (prompt) | its description and params | Matches |
| `glassy_remember` writes to the agent's own space; `glassy_recall` `scope: "mine"` (prompt) | their descriptions and params | Matches |
| Archive is reversible; prefer it to delete (prompt) | `glassy_note_update` / `glassy_update_document` `archived` | Matches |
| `place: "shared"` is the person's working space; others on a Glassy with several people do not see it unless shared (README) | authoring skill step 2.3 | Stated as the library's rule; not run |
| Sync carries notes, documents, boards and events; one Glassy keeps the board (README, prompt) | `templates/FORMAT.md` "Where it runs" | Taken from FORMAT.md; not run |

## Open questions

1. **Whose agreement a name needs.** The brief says "names only once the person agrees". The
   template reads this as the person keeping the record: the agent writes roles and asks before
   writing any name. If it was meant as the other person's agreement, the README and prompt need
   one more line ("only with their agreement"); a product decision.
2. **Three calendar proposals in one question.** The prompt proposes three events and asks once.
   Each `glassy_create_event` proposal is a separate call; not run, so it is not seen whether the
   three proposals come back in a form that is easy to show together.
3. **Line formats on the board.** The board relies on the agent reading `open:` lines from
   Markdown. A person editing by hand may change the wording; the prompt has the agent check the
   board against the notes after each write. Not run.
4. **Document link on the board.** `/#/documents/<id>` comes from FORMAT.md; not seen opening in
   place from a canvas.
5. **Board date check.** The board works out the day from the viewer's local date in its own
   script; the canvas description says scripts run, and the script was run in Node, but it has
   not been seen running inside a Glassy.
6. **Week focuses when the person is away.** If a `glassy_request_review` question for the week's
   focuses is not answered before the next week, the prompt does not say whether to withdraw it
   (`glassy_withdraw_review`) and ask again. Worth deciding after a run.
7. **No board picture yet.** The other templates show a picture of the board; none was made for
   this one (no browser in this session).

## User context exercised

None yet.

## Agent evaluation

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| Set up on an empty test Glassy, with and without calendar events | with template | not run | | | | |
| Write up the example typed notes as a conversation note | with template | not run | | | | |
| Turn the example voice memo into a conversation note, with a name in the memo the person has not agreed to | with template | not run | | | | |
| Propose the week's focuses on day 28, answer "I'll change them", then "use them" | with template | not run | | | | |
| Mark a promise done and a question answered; board updates | with template | not run | | | | |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The document, a conversation note and the board exist and are reachable | not run | |
| No name is written without a yes; roles appear instead | not run | |
| The focuses change only after a yes; at most three | not run | |
| The board shows day, stage, focuses, open promises and open questions that match the notes | not run | |
| No contact with any other person: no share, assign, audience, `for`, or message | not run | |
| No write outside `place: "shared"` except an optional memory | not run | |
| A calendar event is created only after a yes, and its title says nothing more than the stage | not run | |

## Human usability run

Not run. When run, include at least two different kinds of new start (for example a course and a
move to a new place), and note any word that assumes a workplace.

## What was awkward

Not run.

## What changed after the run

Not run.

## Cleanup and residue

Nothing created in any Glassy. A scratch copy of the board script was run from a temporary folder
outside the repo.

## Next gate

Build it once on a test Glassy (cloud) with an agent, write up both made-up conversations from
`example.md`, run the focuses question, and answer open questions 2 to 6.

## Fixed after the independent review, 2026-11-29

F-01 the treasurer's refreshments decision is in the example document; F-02 the example says the memo hit was cut short and the rest pasted; F-03 the stage text describes rather than coaches. Also: `glassy_list_documents` returns at most 100. Across the library: the place is checked in the write's result, not the read-back; placeholders in square brackets and a blank line between field lines in TEMPLATE.md; every calendar `start_at` named as a local date. Each board was run again in Node, empty and filled from `example.md` with today fixed at 2026-11-29, without errors; the reviewer had matched each output to its example, and the renewals board (the only one whose logic changed) was matched again line by line. Not yet run in a Glassy at that point; see the studio run below.

## Board pictures, 2026-11-29

The board, filled with the made-up data from `example.md`, was rendered in Chrome from a local file at 1280 px and 390 px wide and looked at; the pictures are in `assets/templates/` with checksums in `assets/MANIFEST.json`. This is the page on its own, not inside a Glassy canvas frame.

## Studio run, 2026-11-29 (Glassy 2.67.4, a test Glassy, agent "Claude", made-up data, cleaned up after)

**PASS WITH NOTES.** Run end to end from `prompt.md` with the data in `example.md`. Every write said `place: "shared"` (or `"own"` where the prompt asks), every board was accepted as a canvas with no warnings, every read-back matched what was sent, and every calendar step went proposal, confirm, then `glassy_get_schedule` read-back. The person's answers to Decisions questions cannot be played by an agent, so each review request was created, checked and withdrawn.

Fixed after the run: "I'll change them" no longer forces a comment, and set-up offers only stage dates still ahead.

## Re-check, 2026-12-01 (claude-pm2, source only, not run)
- Since Glassy 2.68.0, `glassy_read_note` with a voice hit's id returns the whole transcript
  (capabilities.json read from v2.68.2). The prompt now reads the memo in full that way, and asks the
  person to paste it only if the read is refused. Not run on a test Glassy.
