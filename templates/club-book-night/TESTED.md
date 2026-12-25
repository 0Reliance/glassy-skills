# Tested: club-book-night (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-12-25: verified in headless Chromium
(Playwright) at desktop, Glassy window, and phone sizes with made-up sample data. Not yet used by a
person on their own data.

**Blockers:** none. Next: a real book or supper club runs one meeting night with their own picks.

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
