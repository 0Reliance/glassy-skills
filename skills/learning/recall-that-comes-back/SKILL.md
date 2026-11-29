---
name: recall-that-comes-back
description: Create a deliberate review loop using look-backs, notes, and reminders. Use when you want to revisit material instead of letting it disappear.
compatibility: Glassy capabilities and prerequisites are stated in this card; check the running instance before acting.
metadata:
  status: draft
  family: learning
  works_with: cloud,self-host
  requires: none
  capabilities: notes,search,reminders,calendar
  time_minutes: "15"
  risk: medium
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---
# Recall that comes back

## Promise
I have a simple way to meet important material again.

## For
Anyone building a review habit around notes or saved material. This is not an automated per-note spaced-repetition scheduler.

## Works with
Cloud or self-host, with no agent required. Reminders need the relevant notification/calendar setup and user permission.

## Where in Glassy
Today · Notes · Search · Reminders · Calendar

## Choose your way
| Situation | Route |
|---|---|
| No reminders configured | Use a recurring review note and Today look-backs |
| Reminders are available | Add only the reminder cadence you choose |
| Agent assists | Agent finds candidates; you choose what deserves review |
| Interrupted schedule | Use a small next-review list rather than streaks or penalties |

**Default:** use the shortest safe route that produces the promised artifact. Ask only for missing context that changes feasibility, safety, or route; do not infer user types.

## Before you start
1. Three items worth revisiting.
2. A realistic review day or cadence.
3. Optional notification permission; no reminder is created silently.

## The loop
1. **Choose → mark three items with a review tag or add them to one review note.** Include why each matters.
2. **Recall → write one question or prompt per item.** Make the answer checkable in the source.
3. **Schedule → choose the next review occasion.** Use Today look-backs or an explicitly approved reminder/calendar entry.
4. **Review → answer before reopening the source.** Then check and correct your answer.
5. **Adjust → keep, reschedule, or archive each item.** No streaks, no shame mechanics.
6. **Verify → confirm the review note and any reminder actually exist.** Record the next occasion.

## You end with
Review note or tagged items · three checkable prompts · chosen next-review occasion · optional verified reminder.

## Customize
- Choose cadence, number of items, and review day.
- Use one item when attention/time is limited.
- Offer text, voice, or printed prompts without treating the format as a learning diagnosis.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when
You can find the review note, answer each prompt before looking, and name the next chosen review occasion.

## Variants
- **No-notification:** a pinned review note and Today look-backs.
- **Agent-assisted:** agent proposes candidates and dates; you approve.
- **Reduced scope:** one item and one prompt.

## If it didn't work
- **No reminder arrived:** check notification permission and the actual reminder record; keep the manual review route.
- **The list feels like debt:** cut it to one item or archive it.
- **The prompt is unanswerable:** link a clearer source or rewrite the prompt.

## Do not
- Do not describe date look-backs as a personalized spaced-repetition algorithm.
- Do not create reminders or calendar events without a yes.
- Do not use missed reviews as a failure metric.

## Agent prompt
When an agent participates, use [prompt.md](prompt.md). It must preserve the owner's choices, verify artifacts, respect approval boundaries, and clean up test items.

## Evidence
See [TESTED.md](TESTED.md). This is a source-reviewed draft, not a demonstrated outcome.
