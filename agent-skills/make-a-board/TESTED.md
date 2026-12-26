# Tested: make-a-board

## Gate decision

**Current state:** draft

**Decision and date:** on 2026-12-23 the boards and the script ran on a test Glassy, and an agent (Claude Code) followed the skill from a plain request to a finished board and refreshed it. All of it was on made-up notes, so it stays a draft.

**Blockers:** one person using it on their own notes, and one run with a different agent.

## Product and environment

- Running Glassy version: 2.84.0, a Glassy you run, with made-up data only.
- Our cloud: NOT RUN. The board format is the same there; the buttons that act are not offered.
- Agent: a named agent key, no admin rights.
- Browser: Microsoft Edge on Windows. Other browsers, Macs and real phones: NOT RUN. The boards name fonts for them, but nobody has looked.

## What was run

| Case | Result |
|---|---|
| `board.py build` and `check --example` on all six starters | Passed, about 11,800 to 17,300 characters each |
| `board.py check` on a board with example data | Refused, as it should |
| `board.py publish` for all six, first time | Six boards made, no warnings from Glassy |
| `board.py publish` again with the same id file | The same board updated, no copy made |
| `board.py notes` | Listed 67 notes with id, title, tags, author and dates |
| `board.py notes` with a wrong key | Stopped with "Glassy answered 401", key not shown |
| `GLASSY_URL` with plain http to another machine | Refused before anything was sent |
| All six boards opened in Glassy, and the main control used | Drew and worked |
| The question on family-fridge answered from the board, full screen | Recorded: `glassy_get_review` returned `answered` with the choice pressed |
| The same button in the window that opens from a note | Refused: "A board can't do that." The question stayed open |
| Page looked at 1440 by 900, 1015 by 710 and 390 wide | No script errors, nothing off the side |
| `board.py look` with Edge on Windows | Three pictures at the right sizes. Macs: NOT RUN |
| `board.py look` with Chromium on Linux, now four sizes (25 December 2026) | Four pictures of each starter at 1320 by 735, 2440 by 1140, 1015 by 710 and 390 wide. Three starters were changed to fit the full view and looked at again. The four sizes on Windows: NOT RUN |
| An agent asked for a board from made-up trip details (26 December 2026, test Glassy, 2.87.0 before its release) | It saved a note first, built its own page, and handed over `/#/canvas/<id>`. Opened at laptop, large monitor and phone size, it fits each. It was not allowed to run `board.py`, and said it had not seen the board |
| Every list in the data empty | Each board says what to write first, no script errors |

## Not run

- The board actions for ticking an item, adding one and finishing a job. The skill doesn't teach them.
- A scheduled refresh, and a repeating agent task that rewrites a board.
- A board with real, untidy notes behind it.
- A screen reader.

## Agent evaluation

| Case | Result |
|---|---|
| A page to open each morning, from a week of made-up notes, starting with the skill | Started from morning-house, found an older board with the same name and updated it instead of making a second. All sources named. The headline and calendar pushed the lower rooms off the screen, and the agent said it had not seen the page |
| The same request without the skill first, then "it's plain, use the skill and redraw it" | Drew its own picture, a kitchen in the middle of a redo with each open item on a strip of tape, and a slider that shows what is missed as days pass. Took pictures with `look`, found two misplaced labels and fixed them |
| "Refresh it, leave the design alone, update the same board", after one new note | Same board updated. The two decided items moved to done, the pickup appeared, the headline changed, the design stayed |
| No notes in the week asked about | Said so and made nothing. Asked to go ahead, it used older notes, dated them, and drew the kitchen wall from a measured sketch in them |
| Two notes that disagree about a date | NOT RUN |

The kitchen board said four of its six items were in the kitchen. Three were. The agent did not notice, and an
independent reader did. DESIGN.md now asks for every number to be counted again.

These runs used one agent and one model. In the second case the first, plain page was written as a file outside
Glassy, because the request did not say where the board should go.

## Human usability run

NOT RUN.

## What changed after the run

- The starters were redrawn for the smaller window a note opens in. Four of them had cut text or a crowded layout there.
- ACTIONS.md says to open the board full screen, because of the refusal above.
- `board.py notes` was reading the wrong field names and listed nothing. Fixed and run again.

- `board.py look` is new. The first agent run could not see its own page, and it showed.
- DESIGN.md now asks for the headline, the drawing and the press to fit without scrolling, for the same reason.

## Cleanup and residue

A run leaves the boards you publish and, for family-fridge, one question. The test Glassy was put back afterwards.
