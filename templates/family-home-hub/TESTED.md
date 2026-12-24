# Tested: family-home-hub (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-12-23: run end to end on a self-hosted test
Glassy (Glassy 2.82.2) with a made-up four-person household. Not yet used by a person on their own data.

**Blockers:** none. Next: a real household tries it with their own information.

## Studio run, 2026-12-23

- Running Glassy version: 2.82.2 (self-hosted test instance with People enabled, four made-up seats).
- Created a shared 2x2 hub board and paired it with a household group (`Fenton Family`) while
  keeping parent-only bills in a separate `Parents` group.
- Verified group visibility: both parents saw the restricted board; neither kid seat saw it.
- Verified responsive rendering at desktop (1440 px) and phone (390 px) widths with zero external URLs.
- Not run: a real household trying this template on their own data.

## Product claims and how each was checked

| Claim | Checked against | Result |
|---|---|---|
| Self-contained Canvas HTML board with zero external URLs | `board.html` static check and headless browser render | PASS |
| Group-scoped sharing isolates parent-only notes from other members | Glassy 2.82.2 live REST + Playwright check | PASS |
| Empty state guides first steps | Rendered with empty arrays | PASS |
