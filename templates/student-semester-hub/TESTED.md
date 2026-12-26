# Tested: student-semester-hub (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-12-24: run end to end on a self-hosted test
Glassy (Glassy 2.82.2) with a made-up five-class high-school term. Not yet used by a real student on
their own data.

**Blockers:** none. Next: a real high-school or college student tries it with their own syllabuses.

## Studio run, 2026-12-24

- Running Glassy version: 2.82.2 (self-hosted multi-seat test instance, separate private student login).
- Built the 5-course syllabus matrix, SVG grade-weight bars, 4-week Crunch Radar (catching a
  3-deadline collision week), and 4-column project Kanban (`Sources`, `Outline & Draft`,
  `Revise & Cite`, `Submit`).
- Privacy verified: parent logins saw zero of the student's private school boards or logs.
- Verified responsive rendering at desktop (1440 px) and phone (390 px) widths with zero external URLs.
- Not run: a real student entering live semester syllabuses and using it through midterms.

## Agent run, 2026-12-26

- An agent followed the prompt on a test Glassy (2.87.0 before its release) with made-up data, and
  handed over the board's full view, `/#/canvas/<id>`.
- One run, with three made-up classes. The board flags the week with two due dates and says what was not given.
- The board was opened at laptop, large monitor and phone size, with nothing off the side.

## Product claims and how each was checked

| Claim | Checked against | Result |
|---|---|---|
| Self-contained Canvas HTML board with zero external URLs | `board.html` static check and headless browser render | PASS |
| Private student boards stay hidden from other logins | Glassy 2.82.2 multi-seat privacy test | PASS |
| Empty state guides first steps | Rendered with empty arrays | PASS |
