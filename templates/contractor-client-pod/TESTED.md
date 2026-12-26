# Tested: contractor-client-pod (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-12-26: an agent followed the prompt from start
to finish on a test Glassy (2.87.0 before its release) with made-up data. Not yet used by a person on
their own data.

**Blockers:** none. Next: a real small studio tests one contractor login with an outside helper.

## Agent run, 2026-12-26

- One agent run, on an account without People, so it made a private handoff checklist and gave no
  login. It made the note and the
  board, read them back, and handed over the board's full view, `/#/canvas/<id>`.
- The finished board was opened in the full view on a laptop, a large monitor and a phone size: it fits
  each, with nothing off the side. The test account had no groups, so sharing with one was not run.
- Found and fixed: the wall jumped instead of sliding, and it stayed in place in Founder view, because
  the example's style had no unit. It now moves both ways (its place measured during the move).

## Studio run, 2026-12-25

- Verified `board.html` rendering at `1440x900`, `1015x710`, and `390x844` (zero horizontal
  overflow, zero console errors, zero external URLs).
- Tested **Founder login / Contractor login** toggle: the inline SVG frosted glass partition slides
  shut, locks click visibly into place, and Agency Leadership + Household disappear cleanly in
  Contractor login mode.
- Tested empty-state display confirming first-step instructions render cleanly.
- Not run: live contractor onboarding on a real agency's Glassy instance.

## Product claims and how each was checked

| Claim | Checked against | Result |
|---|---|---|
| Self-contained HTML board with zero external URLs | Static scan and Playwright console check | PASS |
| Sliding partition visually isolates Leadership & Household on Contractor toggle | Playwright click + screenshot inspection | PASS |
| Responsive at desktop, Glassy window, and phone widths | Playwright viewport checks | PASS |
| Empty state guides first steps | Playwright empty-data render check | PASS |
