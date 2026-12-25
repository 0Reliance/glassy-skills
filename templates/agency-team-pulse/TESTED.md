# Tested: agency-team-pulse (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-12-25: verified in headless Chromium
(Playwright) at desktop, Glassy window, and phone sizes with made-up sample data. Not yet used by a
person on their own data.

**Blockers:** none. Next: a real small agency tries it for one week with their own projects.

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
