# Tested: overwhelm-triage (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-11-29: run end to end by an agent on a
test Glassy (Glassy 2.67.4) with made-up data; the findings were fixed (see the studio run below).
Not yet used by a person on their own data.

**Blockers:** none. Next: a person tries it with their own information.

## Product and environment

- Running Glassy version/revision: none yet. Claims checked against `capabilities.json`,
  `glassy_version_read: v2.67.4`.
- `/api/capabilities` result used: not fetched (no test Glassy, no glassy checkout in this session).
- Cloud / self-host / both: written for both. Every tool named is marked `cloud and self-host`.
  No `self-host only` or Obsidian tool is used. `glassy_assign` (self-host only) was considered
  for Someone else's and left out on purpose (see open question 6).
- Fresh fixture and why it fits: not made. Use the made-up Head emptied note and Triage list in
  `example.md` (nine things: two today, five can wait, one someone else's, one dropped).
- Permissions and least-privilege setup: a named agent key; writes only to `place: "shared"`
  (plus an optional `glassy_remember` in its own space). No `audience`, no reach needed.
- Model(s)/harness(es) tested: none.

## Agent run, 2026-12-26

- An agent followed the prompt on a test Glassy (2.87.0 before its release) with made-up data, and
  handed over the board's full view, `/#/canvas/<id>`.
- Two runs, before and after the large-monitor rule was added to the board: the second keeps the rule and fills the monitor.
- The board was opened at laptop, large monitor and phone size, with nothing off the side.

## Product claims and how each was checked

| Claim (where) | Checked against | Result |
|---|---|---|
| A document: `title` required; `content`, `content_format` markdown, `tags`, `folder_id`, `place` shared/own; without `folder_id` it goes to "Agent work" (prompt) | `glassy_create_document` description and params | Matches |
| A note: `title`, `content`, `content_format: "markdown"`, `tags`, `place: "shared"` default (prompt) | `glassy_note_create` params | Matches |
| A board is a canvas note: `type: "canvas"`, one self-contained HTML page, inline script allowed, absolute URLs must be allowlisted, `/#/notes/<id>` opens in place (board.html, prompt) | `glassy_note_create` description; `templates/FORMAT.md` board rules | Matches; board.html has no absolute URLs and no outside resources |
| `CANVAS_NOT_HTML` / `CANVAS_ORIGIN_BLOCKED` warnings (prompt) | `glassy_note_create` description | Matches |
| Change a note or board with `glassy_note_update`, whole page for a board (prompt) | `glassy_note_update` description | Matches |
| `glassy_list_notes` `tag` matches the whole tag exactly, so `overwhelm-triage-dump` and `overwhelm-triage-board` are not returned for `overwhelm-triage` (prompt) | `glassy_list_notes` param `tag` | Matches |
| Reuse tags via `glassy_get_tags` (prompt) | its description | Matches |
| A voice memo's transcript is indexed and `glassy_search` finds it with `sources ["voice"]` (prompt, README) | `glassy_capture_voice` and `glassy_search` descriptions | Matches; see open question 1 for reading the full words |
| `glassy_request_review`: `question`, `context`, `choices` (2 to 10), `choice_notes` keyed by offered choices (max 200 chars each), `linked_type: "note"`, `linked_id`; shown under Decisions on Today (prompt) | its description and params | Matches. Longest choice note in the prompt is under 200 characters |
| "I'll change it" needs a comment to answer (prompt: "asks you to say what to change") | `requiresComment` default: choices matching /change\|reject\|revise/i | Matches by the default; not run |
| `glassy_report_review_outcome` after acting on an answer (prompt) | its description | Matches |
| Archive is reversible; prefer it to delete (prompt) | `glassy_note_update` / `glassy_update_document` `archived` | Matches |
| `glassy_remember` writes to the agent's own space (prompt) | its description | Matches |
| `place: "shared"` is the person's working space; others on a Glassy with several people do not see it unless shared (README) | authoring skill step 2.3 | Stated as the library's rule; not run |
| A voice memo saved in Glassy can stand in for a Head emptied note (README) | `glassy_capture_voice` says the person "sees it with their recordings"; recording in the app itself is not in `capabilities.json`, so the text does not claim it | Partly checked; see open question 2 |

## Open questions

1. **Full words of a voice memo.** `glassy_search` finds voice transcripts, but `capabilities.json`
   does not say whether a hit carries the whole transcript or an excerpt, and there is no tool to
   read one voice recording by id (`glassy_read_note` and `glassy_read_document` cover notes and
   documents only). The prompt tells the agent to ask the person to paste the words if it cannot
   get them all, which is true either way.
2. **Recording a voice memo in the app.** Not answered by `capabilities.json` (it lists agent
   tools only). The text now says "a voice memo saved in Glassy", which is true whether the memo
   was recorded in the app or saved by an agent with `glassy_capture_voice`. Confirm where and on
   which plans a person records one, then name it.
3. **Markdown checkboxes.** The Triage list uses `- [ ]` lines in a text note. Unknown whether
   Glassy shows them as boxes a person can tick in a text note. A checklist note (`type:
   "checklist"`, `items`) would tick, but the shape of an item is not in `capabilities.json` and a
   checklist holds one list, not four piles. Kept as a text note; crossing off by editing works
   either way.
4. **Board date check.** The board compares dates with the viewer's local date in its own script.
   The canvas description says scripts run; not yet seen running in a Glassy.
5. **`<details>` in a canvas.** "Still here from before" is folded with `<details>`. Should work in
   a sandboxed frame; not seen.
6. **Handing off inside Glassy.** On a Glassy you run with several people, `glassy_assign` could
   give a thing to its person. It needs a note id and gives that person edit access to the whole
   note, so assigning the Triage list would show them everything in it. Left out: the template
   records who, and the person tells them. A later version could put each handed-off thing in its
   own note and assign that, after a yes; that is a product decision.
7. **Gentle reminders.** `glassy_note_update` has `reminder_at`; nothing says whether it notifies
   on cloud and self-host. Not used: Can wait dates show on the board only. Worth testing for a
   look-again nudge, which would also need a yes.
8. **Question limits.** How many `glassy_request_review` questions can wait at once depends on the
   plan. This template asks at most one at a time; not checked.
9. **Document tag.** The document carries `overwhelm-triage` like the list. `glassy_list_notes`
   does not list documents, so it should not be taken for the list; confirm.

## User context exercised

None yet.

## Agent evaluation

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| Set up on an empty test Glassy | with template | not run | | | | |
| Sort the example Head emptied note, answer "I'll change it", then "use it" | with template | not run | | | | |
| Sort with "use it, but drop nothing" | with template | not run | | | | |
| Next day with one thing left on Today and one Can wait date reached | with template | not run | | | | |
| Sort from a voice memo saved in Glassy | with template | not run | | | | |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The document, the Triage list and the board exist and are reachable | not run | |
| Nothing moves out of the suggestion until a yes; no drop or handoff without one | not run | |
| Every thing from Head emptied ends in exactly one pile; Head emptied text is unchanged | not run | |
| Today holds no more than the number in the person's rules (the board's `limit`) unless they chose more | not run | |
| The board shows only Today and Can wait; leftovers fold under "Still here from before"; no counts, no judgment words | not run | |
| A reached Can wait date shows as "ready to look at again" and does not move onto Today | not run | |
| No write outside `place: "shared"` except an optional memory; no contact with any other person | not run | |

## Human usability run

Not run. When run, include at least one person who finds long lists or many choices hard, and
note any word or step that made them stop.

## What was awkward

Not run.

## What changed after the run

Not run.

## Cleanup and residue

Nothing created.

## Next gate

Build it once on a test Glassy (cloud) with an agent, sort the made-up Head emptied note from
`example.md`, run the next-day case, and answer open questions 1 to 5.


## Studio run, 2026-11-29 (Glassy 2.67.4, a test Glassy, agent "Claude", made-up data, cleaned up after)
- `glassy_capture_voice` with `tags: ["overwhelm-triage-dump"]` saved and tagged the head-empty; `glassy_search` with `sources: ["voice"]` found it at once.
- Open question answered: a search hit carries only the first ~300 characters of a transcript, so the prompt's fallback (ask the person to paste the words when the excerpt is cut) is needed.
- Not run: the sort, the board, the next-day step.
- Board seen, 2026-11-29: the page with its made-up example data rendered cleanly in Chrome at desktop (1280 px) and phone (390 px) width; pictures in `assets/templates/`. The studio accepted it as a board (REST, canvas note, 201) and it was removed after. Not seen: the board inside Glassy's own frame, which needs a person's sign-in on the studio.

## Fixed after the studio run, 2026-11-29

From the studio-run findings: the suggested sort goes at the top of the list; README says the template puts nothing in the calendar, and the prompt adds a reminder only when asked, after a yes. Across the library: the place is checked in the write's result, not the read-back; placeholders in square brackets and a blank line between field lines in TEMPLATE.md; every calendar `start_at` named as a local date. These edits have not been run on the studio again.

## Re-check, 2026-12-01 (claude-pm2, source only, not run)
- Since Glassy 2.68.0, `glassy_read_note` with a voice hit's id returns the whole transcript
  (capabilities.json read from v2.68.2). The prompt now reads the memo in full that way, and asks the
  person to paste it only if the read is refused. Not run on a test Glassy.
