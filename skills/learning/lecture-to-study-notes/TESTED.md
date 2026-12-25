---
title: lecture-to-study-notes — TESTED (source-reviewed, not run)
type: tested
status: draft
created: 2026-11-30
card: skills/learning/lecture-to-study-notes
review_state: source-reviewed
execution: not-run
gate: hold
reviewer: unassigned
tags: [glassy, skills, tested, learning, listen, card]
---

# `lecture-to-study-notes` — TESTED (source-reviewed, not run)

**Gate decision:** **HOLD.** Source-reviewed only. No lecture has been recorded with Listen and turned into a study page by this card.

## Source review — what was read and what it supports

| Card claim | Source | Status |
|---|---|---|
| Listen is free on every Glassy and saves one note linked to its recording | Glassy docs, Listen page | supported by source |
| With a transcription, each spoken line carries its time; without one, the recording and notes remain | Glassy docs, Listen page: words and timing | supported by source |
| **Words** shows what was said, and tapping a stroke plays what was said just before it was written | Glassy docs, Listen page: play your notes back | supported by source |
| An agent reading a Listen note gets what was said and what was written, in time order, and the pages as pictures | Glassy docs, Listen page: agents can read it | supported by source |
| Handwriting is not turned into text | Glassy docs, Listen page: what Listen does not do yet | supported by source |
| The agent can search, read notes and create a document in the person's working space | Capability map: `glassy_search`, `glassy_read_note`, `glassy_create_document` | supported by source |

**Not checked by source review:** how well an agent's key points match what a lecturer stressed; how reliably handwritten formulas are read from pictures; Listen on a real pen tablet or a locking phone (the Listen page says this has not been tried).

## User context exercised

None. No participant, no scenario, no run.

## Cases to run when this card is scheduled

1. **A 20-minute recorded talk with a transcription and a few strokes.** Expected: five key points with times, open questions, links, five self-test questions, one study page linking back to the Listen note.
2. **No transcription.** Expected: the agent says so and works from the notes only.
3. **Handwritten formula.** Expected: the reading is marked as read from handwriting.
4. **Check against the recording.** Expected: the two points named can be found at their times.
5. **Near-miss trigger.** "Summarize this lecture" should select this card. "Make a course from my notes" should select course-from-your-notes.

## Assertions to check on the run

| Assertion | How to check | Result |
|---|---|---|
| One study page exists, tagged with the course, linking the Listen note | Open it | not run |
| No transcript was copied onto the page | Read the page | not run |
| The Listen note is unchanged | Open it; compare | not run |
| Nothing was shared or published | Check the page's sharing | not run |

## Human usability run

Not run.

## Cleanup and residue

No artifacts were created; no run occurred. Nothing to clean up.

## Next gate

Run cases 1 and 2 first, on a test Glassy with a made-up lecture. Until then this card stays a draft.

## Studio run, 2026-12-24

- Format previewed on a self-hosted test Glassy (Glassy 2.82.2) inside a made-up 11th-grade student
  workspace using a structured five-key-point, timestamped study document paired with two open
  questions and five self-test prompts.
- Not run: live audio recording capture via Listen + real transcript extraction end to end.
