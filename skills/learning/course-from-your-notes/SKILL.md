---
name: course-from-your-notes
description: Build a small course outline and first lesson from your own linked notes. Use when your archive contains a subject you want to teach or revisit.
compatibility: Glassy capabilities and prerequisites are stated in this card; check the running instance before acting.
metadata:
  status: draft
  family: learning
  works_with: cloud,self-host
  requires: agent-optional
  capabilities: search,documents,notes,graph
  time_minutes: "35"
  risk: low
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---
# A course from your notes

## Promise
My notes become an ordered lesson path I can actually use.

## For
A teacher, student, coach, or self-directed learner with several notes on one subject. No existing course is assumed; this card creates a small first version.

## Works with
Cloud or self-host, with or without an agent. Existing graph links help but are not required.

## Where in Glassy
Search · Notes · Documents · Knowledge graph

## Choose your way
| Situation | Route |
|---|---|
| Few notes | Create a three-part mini-course |
| Existing linked vault | Use graph neighborhoods and backlinks to select sources |
| Agent assists | Agent proposes order and drafts; you check fidelity to sources |
| You prefer audio/video later | Keep the text course as the source and add media deliberately |

**Default:** use the shortest safe route that produces the promised artifact. Ask only for missing context that changes feasibility, safety, or route; do not infer user types.

## Before you start
1. One subject and a learner/audience, even if that learner is you.
2. Three to eight real source notes.
3. A modest outcome: what someone can explain or do after the first lesson.

## The loop
1. **Search/graph → select real source notes.** Read them and remove duplicates or weak sources.
2. **Frame → write the learner outcome and prerequisites.** Cut topics that do not serve it.
3. **Organize → create three modules: foundation, application, review.** Link every module to its sources.
4. **Draft → write the first lesson with one example and one practice prompt.** Keep source claims distinguishable from your explanation.
5. **Recall → add three questions whose answers can be checked in the sources.** Do not call this a personalized spaced-repetition schedule.
6. **Verify → follow the source links and try the practice prompt.** Record what is missing for the next lesson.

## You end with
Course document · linked source list · first lesson · practice and recall prompts · next-lesson gap note.

## Customize
- Choose learner, scope, and lesson length.
- Use three modules before adding more.
- Offer summary, text, and optional media without assuming a preferred learning style.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when
A learner can open the course, complete the first lesson, answer the prompts from the material, and see what comes next.

## Variants
- **Mini-course:** three notes, three modules, one lesson.
- **Existing vault:** use graph links to discover the order.
- **Agent-assisted:** agent drafts; the author verifies source fidelity and teaches the lesson.

## If it didn't work
- **There is not enough material:** narrow the outcome or record the source gap; do not invent content.
- **The course is only an outline:** finish one lesson and practice prompt.
- **A source link fails:** repair or remove the module dependency.

## Do not
- Do not claim a complete course exists because a board or outline exists.
- Do not add unsupported facts to make the lessons feel full.
- Do not infer a learning style or fixed learner ability.

## Agent prompt
When an agent participates, use [prompt.md](prompt.md). It must preserve the owner's choices, verify artifacts, respect approval boundaries, and clean up test items.

## Evidence
See [TESTED.md](TESTED.md). This is a source-reviewed draft, not a demonstrated outcome.
