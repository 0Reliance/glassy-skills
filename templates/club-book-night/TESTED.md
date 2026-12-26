# Tested: club-book-night (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-12-26: an agent followed the prompt from start
to finish on a test Glassy (2.87.0 before its release) with made-up data. Not yet used by a person on
their own data.

**Blockers:** none. Next: a real book or supper club runs one meeting night with their own picks.

## Agent run, 2026-12-26

- One agent run. It made the note and the
  board, read them back, and handed over the board's full view, `/#/canvas/<id>`.
- The finished board was opened in the full view on a laptop, a large monitor and a phone size: it fits
  each, with nothing off the side. The test account had no groups, so sharing with one was not run.
- Seen in the run: a vote pressed on the board is not saved. The agent says so, and the count lives in
  the note.

## Studio run, 2026-12-25

- Verified `board.html` rendering at `1440x900`, `1015x710`, and `390x844` (zero horizontal
  overflow, zero console errors, zero external URLs).
- Tested **This month's night / Next month's vote** mode switch and interactive book-spine voting
  buttons via pointer and keyboard: vote counts and SVG spine heights update immediately and reverse
  cleanly on second press.
- Tested empty-state display confirming first-step instructions render cleanly.
- Not run: live multi-member voting inside a real club's Glassy group.

## Product claims and how each was checked

| Claim | Checked against | Result |
|---|---|---|
| Self-contained HTML board with zero external URLs | Static scan and Playwright console check | PASS |
| Interactive bookshelf vote updates SVG tallies live and is reversible | Playwright click + keyboard press | PASS |
| Responsive at desktop, Glassy window, and phone widths | Playwright viewport checks | PASS |
| Empty state guides first steps | Playwright empty-data render check | PASS |
