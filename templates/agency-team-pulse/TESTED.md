# Tested: agency-team-pulse (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-12-26: an agent followed the prompt from start
to finish on a test Glassy (2.87.0 before its release) with made-up data. Not yet used by a person on
their own data.

**Blockers:** none. Next: a real small agency tries it for one week with their own projects.

## Agent run, 2026-12-26

- Two agent runs, with and without a private founders note. In the second, the figures were only in the private note, and the board said "Kept in the founders note". It made the note and the
  board, read them back, and handed over the board's full view, `/#/canvas/<id>`.
- The finished board was opened in the full view on a laptop, a large monitor and a phone size: it fits
  each, with nothing off the side. The test account had no groups, so sharing with one was not run.
- Found and fixed: the first prompt did not say that the switch only hides words on the screen. The
  prompt and the board's last line now do.

## Studio run, 2026-12-25

- Verified `board.html` rendering at `1440x900`, `1015x710`, and `390x844` (zero horizontal
  overflow, zero console errors, zero external URLs).
- Tested **Staff view / Founders view** interactive switch via mouse and keyboard: private budget
  and scope lines stay hidden in Staff view and appear only in Founders view.
- Tested empty-state display (`Clear data` check) confirming clear onboarding guidance.
- Not run: live multi-person group isolation on a real team's Glassy; a real agency using it for a
  full week.

## Product claims and how each was checked

| Claim | Checked against | Result |
|---|---|---|
| Self-contained HTML board with zero external URLs | Static scan and Playwright console check | PASS |
| Interactive Staff / Founders switch works by pointer and keyboard | Playwright click + keyboard press | PASS |
| Responsive at desktop, Glassy window, and phone widths | Playwright viewport & screenshot inspection | PASS |
| Empty state guides first steps | Playwright empty-data render check | PASS |
