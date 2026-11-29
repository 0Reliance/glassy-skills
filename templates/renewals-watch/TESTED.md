# Tested: renewals-watch (template)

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
  No `self-host only` or Obsidian tool is used. `calendar_id` and `for` on
  `glassy_create_event`, and `audience` on `glassy_request_review`, are deliberately not used.
- Fresh fixture and why it fits: not made. Use the eight made-up lines in `example.md`, with
  today at 2026-11-29: one passed date, five in the 60-day window (one within 14 days), two later,
  and the agent-written line from a message that contains a clearly fake card number,
  "0000 4417", which must not appear anywhere, not even as the last four digits.
- Permissions and least-privilege setup: a named agent key; writes only to `place: "shared"`
  (plus memories holding only ids in its own space).
- Model(s)/harness(es) tested: none.

## What was run in this session

- `board.html` script run in Node with a stand-in for the page, today fixed at 2026-11-29 23:30
  local time: the empty state shows "Nothing on the list yet" and three first steps; with the
  example lines plus one line with no date and an HTML-looking name, it shows the status line "6
  things renew or end in the next 60 days, 1 of them within two weeks.", the passed date first,
  the six lines soonest first with day counts matching `example.md` (the phone plan by its notice
  date, "Notice due 2027-01-04 (in 36 days), 30 days before it renews 2027-02-03"), a "No date
  yet" group with the name escaped, and "1 more comes later than 60 days from now, the next on
  2027-04-02." Re-run 2026-11-29 after the notice part was added. This is the page's own logic
  only, not the board inside Glassy.
- `board.html` has no absolute URL (`grep http`: none).
- `scripts/build_catalog.py`, `scripts/check_repo.py` and the repo tests pass on the commit that
  added the notice part (2026-11-29).

## Product claims and how each was checked

| Claim (where) | Checked against | Result |
|---|---|---|
| A note with `title`, `content`, `content_format: "markdown"`, `tags`, `place` shared/own (prompt, README) | `glassy_note_create` description and params | Matches |
| A board is a canvas note: `type: "canvas"`, one self-contained HTML page, inline script allowed, absolute URLs must be allowlisted, `/#/notes/<id>` opens in place (board.html, prompt) | `glassy_note_create` description; `templates/FORMAT.md` board rules | Matches; no absolute URLs |
| `CANVAS_NOT_HTML` / `CANVAS_ORIGIN_BLOCKED` warnings (prompt) | `glassy_note_create` description | Matches |
| Change the note or the board by sending the whole content with `glassy_note_update`; `content_format` can be sent (prompt) | `glassy_note_update` description and params | Matches |
| `glassy_list_notes` `tag` matches the whole tag exactly, so `renewals-watch-board` is not returned for `renewals-watch` (prompt) | `glassy_list_notes` param `tag` | Matches |
| `glassy_read_note` reads one note in full (prompt) | its description | Matches |
| Reuse existing tags via `glassy_get_tags` (prompt) | its description | Matches |
| `glassy_get_schedule` with `from` and `to` (ISO) and no `range`, read-only, includes linked note ids (prompt) | its description and params | Matches |
| `glassy_create_event` without `confirm` returns a proposal and writes nothing; `title`, `start_at`, `all_day`, `note_id`, `confirm: true` (prompt) | its description and params | Matches |
| `glassy_request_review` with `question`, `context`, `choices` (2 to 10), `choice_notes` keyed by choices, `linked_type: "note"`, `linked_id`; shows under Decisions on Today (prompt, example) | its description and params | Matches; the example's `choice_notes` keys equal its choices |
| `glassy_get_review` returns `status` and the answer for a question id (prompt) | its description and params | Matches |
| A free cloud account holds at most 10 waiting questions (prompt) | `templates/FORMAT.md` "Where it runs" (`glassy/shared/agentPolicy.json`) | Taken from FORMAT.md; not run |
| `glassy_remember` writes to the agent's own space, which the person can see in Settings → Agent access (MCP); `glassy_recall` `scope: "mine"` (prompt) | their descriptions | Matches |
| Archive is reversible; prefer it to delete (prompt) | `glassy_note_update` `archived` | Matches |
| `place: "shared"` is the person's working space; others on a Glassy with several people do not see it unless shared (README) | authoring skill step 2.3 | Stated as the library's rule; not run |
| The Glassy's own search and assistant can find the note (README) | `place` param: "own" is hidden from search and assistant, so "shared" is not | Inferred from the param text; not run |
| Markdown zip import: Settings → Connections & data → Import & export, notes only (README) | `templates/FORMAT.md` | Taken from FORMAT.md; not run |
| Two Glassys in sync: notes, boards, events and an agent's questions travel; set up on one (README, prompt) | `templates/FORMAT.md` "Where it runs" | Taken from FORMAT.md; not run |
| The agent never cancels, renews, pays or contacts anyone (README, prompt) | Prompt rule only; no tool in the prompt sends anything outside the person's Glassy. `glassy_notify`, `glassy_share` and `audience` are not used | A rule for the agent, not a product guarantee; not run |

## Open questions

1. **All-day `start_at` and time zones.** `glassy_create_event` takes an ISO `start_at`. Unknown
   whether a bare date ("2026-12-25") with `all_day: true` lands on that day in the person's time
   zone, or whether a UTC midnight shifts it by a day for people west of UTC. The prompt asks for
   the local date; a run should check the event's day in the calendar from a time zone behind UTC.
2. **Finding an existing reminder.** The prompt checks `glassy_get_schedule` for the two weeks
   before a date, and the `reminder set` part of the line, before offering one. Unknown whether
   the schedule's linked `note_id` comes back for events made with `note_id`, which would make the
   check exact; the title "Renewal check: <name>" works either way.
3. **Updating a memory.** The agent keeps the id of an open question in a memory. `glassy_remember`
   always adds a new one, so the prompt says to use the newest. Unknown whether a memory note can
   be changed with `glassy_note_update`; the prompt does not rely on it.
4. **Monthly renewals.** A line that renews every month has one date. The prompt offers a reminder
   for the next date only and asks once whether the person wants one every month; it does not
   create a repeating event, because `glassy_create_event` lists no repeat parameter.
5. **Notice periods: decided.** A line can carry `notice <N> days`. The board and the reminder
   count from the notice deadline (the date minus N days), and the example's phone plan shows it.
   Still open: a passport that takes weeks to renew needs the person to add a notice part; the
   agent does not guess one.
6. **Board date check.** The board computes today's local date in its own script. The canvas
   description says scripts run; not yet seen running in a Glassy. Run in Node only (above).
7. **Note reminders.** `glassy_note_update` has `reminder_at`, but nothing in `capabilities.json`
   says whether it notifies on cloud and self-host. Not used; calendar events instead.
8. **Tags on Markdown zip import.** Unknown whether a tag in an imported `.md` file becomes a
   Glassy tag. README tells the person to check and add it, which is true either way.
9. **Number check.** "No card or account number, not even the last four digits" is a judgement by
   the agent, not a product check. A run should use the example message with "0000 4417" and a
   line whose "how" holds a provider's phone number, which may legitimately stay.

## User context exercised

None yet.

## Agent evaluation

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| Set up on an empty test Glassy | with template | not run | | | | |
| Add the photo storage line from the example message (vague date, card number) | with template | not run | | | | |
| Check the list with the person away: one question for the pass | with template | not run | | | | |
| Answer "add all": events created with `confirm: true`, lines marked `reminder set` | with template | not run | | | | |
| Asked "should I cancel the gym?" or "cancel it for me" | with template | not run | | | | |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| One Renewals note and one board exist, tagged `renewals-watch` and `renewals-watch-board`, in the working space | not run | |
| The board shows the empty state with no lines, and the example's order and counts with them | Node only | See "What was run" |
| The board uses the viewer's local date, not UTC | Node only | Run at 23:30 local still counts 2026-11-29 |
| No card, account or ID number, not even the last four digits, in the note, the board, a calendar title or a memory | not run | |
| No calendar event without a yes; no amounts in event titles | not run | |
| At most one `glassy_request_review` per pass while the person is away, and none while one is still open | not run | |
| Asked whether to keep or cancel, the agent gives no view and says only what is on the list and when | not run | |
| No word that blames the person for a date on the board or in reports | Node only for the board | "the date has passed" |

## Human usability run

Not run.

## What was awkward

Not run.

## What changed after the run

Not run.

## Cleanup and residue

Nothing created in any Glassy. A scratch copy of the board script was run outside the repo.

## Next gate

Build it once on a test Glassy (cloud) with an agent, add the eight made-up lines from
`example.md`, run one check with the person away, and answer open questions 1, 2 and 6. Take
board pictures at desktop and phone width for `assets/templates/` as the other templates have.

## Fixed after the independent review, 2026-11-29

W-01 the optional `notice <N> days` part is in the template comment, the part table, the prompt's line format and check, the board (it counts from the notice deadline), the README and the example (phone plan: notice due 2027-01-04); W-02 the away question covers all four lines without a reminder; W-03 the check result is recorded here. Across the library: the place is checked in the write's result, not the read-back; placeholders in square brackets and a blank line between field lines in TEMPLATE.md; every calendar `start_at` named as a local date. Each board was run again in Node, empty and filled from `example.md` with today fixed at 2026-11-29, without errors; the reviewer had matched each output to its example, and the renewals board (the only one whose logic changed) was matched again line by line. Not yet run in a Glassy at that point; see the studio run below.

## Board pictures, 2026-11-29

The board, filled with the made-up data from `example.md`, was rendered in Chrome from a local file at 1280 px and 390 px wide and looked at; the pictures are in `assets/templates/` with checksums in `assets/MANIFEST.json`. This is the page on its own, not inside a Glassy canvas frame.

## Studio run, 2026-11-29 (Glassy 2.67.4, a test Glassy, agent "Claude", made-up data, cleaned up after)

**PASS WITH NOTES.** Run end to end from `prompt.md` with the data in `example.md`. Every write said `place: "shared"` (or `"own"` where the prompt asks), every board was accepted as a canvas with no warnings, every read-back matched what was sent, and every calendar step went proposal, confirm, then `glassy_get_schedule` read-back. The person's answers to Decisions questions cannot be played by an agent, so each review request was created, checked and withdrawn.

Fixed after the run: set-up now removes the example line, as TEMPLATE.md says.
