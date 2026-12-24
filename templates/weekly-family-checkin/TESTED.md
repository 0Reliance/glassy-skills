# Tested: weekly-family-checkin (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-12-23: run end to end on a self-hosted test
Glassy (Glassy 2.82.2) with four made-up seats. Not yet used by a person on their own data.

**Blockers:** none. Next: a real household tries it on their own schedule.

## Studio run, 2026-12-23

- Running Glassy version: 2.82.2 (self-hosted test instance with People enabled).
- Created a recurring weekly `Check-ins` prompt (`weekly`, Sunday 18:00 America/New_York) aimed at
  the four-person household group (`Fenton Family`).
- Triggered a round and submitted one answer from each of the four test seats; verified all four
  answers gathered on the linked board and appeared cleanly in **People → Check-ins**.
- Verified responsive rendering at desktop (1440 px) and phone (390 px) widths with zero external URLs.
- Not run: a real household trying this template on their own data.

## Product claims and how each was checked

| Claim | Checked against | Result |
|---|---|---|
| Self-contained Canvas HTML board with zero external URLs | `board.html` static check and headless browser render | PASS |
| Weekly check-in accepts answers from each member in the target group | Glassy 2.82.2 `POST /api/people/checkins/:id/answer` | PASS |
| Empty state renders cleanly before any answers arrive | Rendered with empty array | PASS |
