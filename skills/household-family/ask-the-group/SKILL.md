---
name: ask-the-group
description: Ask a group a real question and choose how the answer will be decided. Use when a household, club, or team needs a recorded group decision.
compatibility: Check the running Glassy capabilities, People/seat setup, permissions, and sync support before acting.
metadata:
  status: draft
  family: household-family
  works_with: self-host
  requires: seat-pack,agent-reach
  capabilities: people,decisions,groups,reviews,today
  time_minutes: "20"
  risk: medium
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---
# Ask the group

## Promise
Everyone knows the question, the decision rule, and what the result commits us to.

## For
A group facing one real choice with clear consequences. If you want a recurring status question rather than a decision, use weekly-group-check-in.

## Works with
Self-hosted Glassy with People and the supported agent question route. Do not assume a People-screen creation button exists; the documented agent path is the dependable route to test.

## Where in Glassy
People · Decisions · Today · Groups · Activity

## Choose your way
| Situation | Route |
|---|---|
| First acceptable answer should settle it | Anyone / first-answer rule |
| Everyone should answer before the result | Everyone rule; the most-supported answer after all respond |
| More than half should support the choice | Majority rule |
| One named decider owns the choice | Person rule; everyone else advises |
| You only want opinions | Advisory poll; no automatic decision |

**Default:** choose the smallest fresh fixture that proves the stated outcome. Ask only for missing context that changes feasibility, safety, or route; do not infer roles or identity.

## Before you start
1. One real decision and a defined audience.
2. Two to four choices, each with a consequence note.
3. A decision rule chosen before answers arrive, plus the required agent reach.

## The loop
1. **Frame → write the question and why it matters now.** Link the plan, meal, budget, or other artifact being decided.
2. **Choices → write distinct answers and what each commits to.** Avoid false either/or choices.
3. **Rule → choose first answer, everyone, majority, one decider, or advisory.** Explain why it fits the stakes.
4. **Agent → ask the selected audience through the supported route.** Record who asked and do not act as a member.
5. **People → answer from their own Today.** The question shows the choices and linked context.
6. **Resolve → let the selected rule determine the result.** Do not change the rule because you dislike the answer.
7. **Close → record the outcome and the action taken.** Read the decision and linked artifact back.

## You end with
Group question · audience and decision rule · choices with consequences · recorded result · outcome/action receipt.

## Customize
- Choose audience, rule, and deadline behavior where supported.
- Use plain language and few choices.
- Offer text answers and an accessible linked artifact; no chart is required.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when
The group can see the same question and rule, the result follows that rule, and someone has recorded what happened next.

## Variants
- **Low-stakes:** first acceptable answer.
- **Shared commitment:** everyone responds before the majority result.
- **Accountable owner:** one decider with advisers.
- **Exploration:** advisory poll without a fake decision.

## If it didn't work
- **The audience is wrong:** withdraw the open question and create a corrected one; do not edit history silently.
- **The choices overlap:** revise before answers arrive.
- **The result is unclear:** leave it open and record why rather than forcing a majority.

## Do not
- Do not change the decision rule mid-vote without a new explicit decision.
- Do not let an agent vote as a person.
- Do not use majority for a safety/rights decision that belongs to an accountable admin or owner.

## Agent prompt
Use [prompt.md](prompt.md) whenever an agent participates. The agent acts under its own named identity, respects People/reach/approval boundaries, reads back every artifact, and accounts for cleanup.

## Evidence
See [TESTED.md](TESTED.md). This is a source-reviewed draft. No multiuser or paired-instance run is claimed.
