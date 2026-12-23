# Tested: make-a-board

## Gate decision

**Current state:** draft

**Decision and date:** the boards and the script ran on a test Glassy on 2026-12-23. An agent has not yet followed the whole skill from a person's request, so it stays a draft. No person has tried it on their own notes.

**Blockers:** one full run by an agent that has only this folder and a person's question.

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
| Every list in the data empty | Each board says what to write first, no script errors |

## Not run

- The board actions for ticking an item, adding one and finishing a job. The skill doesn't teach them.
- A scheduled refresh, and a repeating agent task that rewrites a board.
- A board with real, untidy notes behind it.
- A screen reader.

## Agent evaluation

| Case | Result |
|---|---|
| "Make me a board I can open each morning" with a week of made-up notes | NOT RUN |
| Two notes that disagree about a date | NOT RUN |
| Fewer than three notes on the subject | NOT RUN |

## Human usability run

NOT RUN.

## What changed after the run

- The starters were redrawn for the smaller window a note opens in. Four of them had cut text or a crowded layout there.
- ACTIONS.md says to open the board full screen, because of the refusal above.
- `board.py notes` was reading the wrong field names and listed nothing. Fixed and run again.

## Cleanup and residue

A run leaves the boards you publish and, for family-fridge, one question. The test Glassy was put back afterwards.
