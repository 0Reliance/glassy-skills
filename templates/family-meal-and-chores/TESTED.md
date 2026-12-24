# Tested: family-meal-and-chores (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-12-23: run end to end on a self-hosted test
Glassy (Glassy 2.82.2) with a made-up four-person household. Not yet used by a person on their own data.

**Blockers:** none. Next: a real household tries it on their own week.

## Studio run, 2026-12-23

- Running Glassy version: 2.82.2 (self-hosted test instance with People enabled).
- Created a shared meal-plan board and a shared five-item family jobs checklist; assigned all five
  items natively across four seats with due dates (one marked complete).
- Pointed a logged-out kitchen wall display (`group_displays`) directly at the checklist note and
  verified large touch-friendly checkboxes, the `+ Add` bar, and zero private note leakage.
- Verified a subtle note for builders: checklist items created through REST use `completed`, while
  the shared display view checks `done`; keep both aligned when seeding via API.
- Not run: a real household trying this template on their own data.

## Product claims and how each was checked

| Claim | Checked against | Result |
|---|---|---|
| Self-contained Canvas HTML board with zero external URLs | `board.html` static check and headless browser render | PASS |
| Shared display renders checklist items with touch-friendly checkboxes | Glassy 2.82.2 logged-out display route + Playwright capture | PASS |
| Assignments surface under Assigned to you on Today | Verified across all four test seats | PASS |
