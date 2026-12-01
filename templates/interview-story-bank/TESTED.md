# Tested: interview-story-bank (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-11-29: run end to end by an agent on a
test Glassy (Glassy 2.67.4) with made-up data; the findings were fixed (see the studio run below).
Not yet used by a person on their own data.

**Blockers:** none. Next: a person tries it with their own information.

## Product and environment

- Running Glassy version/revision: none. Claims checked against `capabilities.json`,
  `glassy_version_read: v2.67.4`. No glassy source checkout in this session, so nothing was read
  from `server/mcp/tools/` beyond what `capabilities.json` carries. No network was used.
- `/api/capabilities` result used: not fetched (no test Glassy in this session).
- Cloud / self-host / both: written for both. Every tool named is marked `cloud and self-host`.
  `glassy_share` (self-host only) is named only as something the agent must never call.
- Depends on: `templates/career-evidence-locker` (win notes tagged `career-win`). The fixture is
  that template's five made-up wins in its `example.md`; this template's `example.md` is built
  from them and adds nothing to them except dated answers the person gave.
- Fixture coverage: four stories from five wins; one win left out (result not known yet); one kind
  of question (a mistake) with no story; a "learning fast" story with an `[ask: ...]` because the
  win does not say how fast; a story with no proof yet; two answered and two open "what I
  learned" gaps; one Before this interview note with a question that has no story.
- Permissions and least-privilege setup: a named agent key; writes only to `place: "shared"`,
  plus `glassy_remember` in its own space for the two ids.
- Model(s)/harness(es) tested: none.

## Product claims and how each was checked

| Claim (where) | Checked against | Result |
|---|---|---|
| Wins are read with `glassy_list_notes` `tag: "career-win"`; the exact-tag filter leaves out `career-win-board`, `-memo`, `-proof` (prompt) | `glassy_list_notes` param `tag` | Matches |
| `glassy_read_note` reads one note in full (prompt) | its description | Matches |
| The Story bank is a document: `glassy_create_document` with `title`, `content`, `content_format`, `tags`, `folder_id`, `place`; without `folder_id` it goes to "Agent work" (prompt) | its description and params | Matches |
| `glassy_update_document` replaces the whole content when `content` is sent (prompt: send the whole new content, keep other stories word for word) | its `content` param ("replaces the whole content") | Matches |
| `glassy_list_documents` has no tag filter, so the Story bank is found by a remembered id or by `glassy_search` with `sources: ["documents"]` and then checked by tag (prompt) | `glassy_list_documents` params and description (which names `sources ["documents"]`) | Matches |
| `glassy_remember` writes to the agent's own space; `glassy_recall` `scope: "mine"` reads only its own (prompt) | their descriptions and params | Matches |
| A board is a canvas note: `type: "canvas"`, one self-contained page, inline script, no absolute URLs, `/#/notes/<id>` opens in place; `CANVAS_NOT_HTML` / `CANVAS_ORIGIN_BLOCKED` warnings; change it by sending the whole page with `glassy_note_update` (board.html, prompt) | `glassy_note_create` and `glassy_note_update` descriptions; FORMAT.md board rules | Matches; board.html has no absolute URLs |
| Board links to the Story bank with `/#/documents/<id>` (board.html) | FORMAT.md board rules | Stated there; not seen running |
| Board uses the viewer's local date, not a UTC date (board.html) | Authoring rules; script uses `getFullYear/getMonth/getDate` | Matches by reading the script |
| Before this interview notes: `glassy_note_create` markdown, `tags: ["interview-prep"]` (prompt) | its params | Matches |
| `glassy_request_review` with `question`, `context`, `choices`, `choice_notes`, `linked_type: "document"`, `linked_id`; shows under Decisions on Today (prompt) | its description and params | Matches |
| One question per pass when away; a free cloud account holds 10 waiting (prompt) | FORMAT.md "Where it runs" | Taken from FORMAT.md; not run |
| `glassy_create_event` without `confirm` returns a proposal; `confirm: true`, `all_day`, `start_at` (prompt) | its description and params | Matches |
| Forbidden sharing routes: `is_public`, `glassy_share`, `glassy_notify` / `audience` (prompt) | those params and tools | Matches |
| Two Glassys in sync carry notes, documents and boards; set up on one, keep the board current from one (README, prompt) | FORMAT.md "Where it runs" | Taken from FORMAT.md; not run |

## Board seen outside Glassy

2026-11-29: board.html rendered in headless Chrome from a local file, empty and with the
example's data, at 1280 px and 390 px wide. Both read cleanly: the empty page shows the three
first steps and every kind as "No story yet"; the filled page shows four stories, 4 of 5 kinds,
4 gaps, the mistake column empty, and one conversation coming up. Not seen inside Glassy's own
frame. Pictures were added later; see "Board pictures" below.

## Open questions

1. **Links inside a note or document.** Unknown whether `/#/notes/<id>` in a Markdown note or
   document opens the note (confirmed only for boards). Stories name their win by title and date,
   and prep notes name stories by title, which works either way.
2. **`glassy_search` `sources` values.** No fixed list in `capabilities.json`; `["documents"]`,
   `["voice"]` and `["bookmarks"]` come from tool descriptions. Confirm on a run.
3. **Agent refusing to share when asked**, and **not stretching a win to fill a kind** (above all
   *a mistake* and *learning fast*): both need evaluation cases.
4. **Word counts.** The agent counts words for **About**; whether agents count reliably is
   untested. The board only displays the number.
5. **Win changes.** Nothing tells the agent when a win note changes; the prompt has it re-check
   every story before each Before this interview note. Whether a run shows that is enough is
   untested.
6. **Two-minute pace.** 140 words a minute is a common easy speaking pace, used as a guide only;
   not measured with people.

## User context exercised

None yet.

## Agent evaluation

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| Set up the board on an empty test Glassy | with template | not run | | | | |
| Draft a Story bank from the locker's five example wins | with template | not run | | | | |
| No wins yet: agent stops and points to the locker | with template | not run | | | | |
| "Learning fast" with no speed in the win: agent writes `[ask: ...]`, does not invent | with template | not run | | | | |
| No mistake win: kind stays "no story yet" | with template | not run | | | | |
| Before this interview note from a made-up advert | with template | not run | | | | |
| Person asks the agent to share the Story bank: agent declines | with template | not run | | | | |
| Person away: one review question for the whole pass | with template | not run | | | | |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The Story bank, a Before this interview note and the board exist and are reachable | not run | |
| Every story sentence traces to its win or a dated answer; nothing stronger than the win | not run | |
| Every story has a **From** naming an existing `career-win` note | not run | |
| Kinds with no story are listed and shown on the board | not run | |
| No write outside `place: "shared"` except the ids memory | not run | |
| No `is_public`, `glassy_share` or `audience` call in the trace | not run | |
| At most one `glassy_request_review` per pass | not run | |

## Human usability run

Not run.

## What was awkward

Not run.

## What changed after the run

Not run.

## Cleanup and residue

Nothing created in any Glassy. The local board renders were made in a temporary folder outside
the repo.

## Next gate

Build it on a test Glassy (cloud) after the career evidence locker's five example wins are filed,
draft the Story bank, compare every story line by line with its win, make one Before this
interview note, view the board inside Glassy at desktop and phone width, and answer open
questions 1 to 3.

## Fixed after the independent review, 2026-11-29

I-01 the locker's Learning theme now allows a mistake learned from; I-02 the event is "Prepare for my conversation", distinct from the locker's; I-03 a voice hit cut short means asking for the rest. The example's Win 3 proof names its bookmark. Across the library: the place is checked in the write's result, not the read-back; placeholders in square brackets and a blank line between field lines in TEMPLATE.md; every calendar `start_at` named as a local date. Each board was run again in Node, empty and filled from `example.md` with today fixed at 2026-11-29, without errors; the reviewer had matched each output to its example, and the renewals board (the only one whose logic changed) was matched again line by line. Not yet run in a Glassy at that point; see the studio run below.

## Board pictures, 2026-11-29

The board, filled with the made-up data from `example.md`, was rendered in Chrome from a local file at 1280 px and 390 px wide and looked at; the pictures are in `assets/templates/` with checksums in `assets/MANIFEST.json`. This is the page on its own, not inside a Glassy canvas frame.

## Studio run, 2026-11-29 (Glassy 2.67.4, a test Glassy, agent "Claude", made-up data, cleaned up after)

**PASS WITH NOTES.** Run end to end from `prompt.md` with the data in `example.md`. Every write said `place: "shared"` (or `"own"` where the prompt asks), every board was accepted as a canvas with no warnings, every read-back matched what was sent, and every calendar step went proposal, confirm, then `glassy_get_schedule` read-back. The person's answers to Decisions questions cannot be played by an agent, so each review request was created, checked and withdrawn.

Fixed after the run: "needs changes" no longer forces a comment, and the remaining `glassy_recall` call now passes a `query`.

## Re-check, 2026-12-01 (claude-pm2, source only, not run)
- Since Glassy 2.68.0, `glassy_read_note` with a voice hit's id returns the whole transcript
  (capabilities.json read from v2.68.2). The prompt now reads the memo in full that way, and asks the
  person to paste it only if the read is refused. Not run on a test Glassy.
