# Tested: scoped-ai-boundary (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-12-25: verified in headless Chromium
(Playwright) at desktop, Glassy window, and phone sizes with made-up sample data. Not yet used by a
person on their own data.

**Blockers:** none. Next: a real household or studio records their live helper keys and tests a
refusal check.

## Studio run, 2026-12-25

- Verified `board.html` rendering at `1440x900`, `1015x710`, and `390x844` (zero horizontal
  overflow, zero console errors, zero external URLs).
- Tested **Agency helper / Family helper / AI off** 3-way selector: SVG cyan signal lines route only
  to allowed chambers, red circuit breakers appear on blocked walls, and **AI off** darkens all six
  lines cleanly.
- Tested empty-state display confirming first-step instructions render cleanly.
- Not run: live key-revocation refusal test on an external person's self-hosted Glassy.

## Product claims and how each was checked

| Claim | Checked against | Result |
|---|---|---|
| Self-contained HTML board with zero external URLs | Static scan and Playwright console check | PASS |
| 3-way switch updates SVG circuit paths and circuit breakers accurately | Playwright click + screenshot inspection | PASS |
| Responsive at desktop, Glassy window, and phone widths | Playwright viewport checks | PASS |
| Empty state guides first steps | Playwright empty-data render check | PASS |
