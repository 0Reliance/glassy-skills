---
name: meeting-to-movement
description: Turn meeting notes into decisions, owners, and a reviewable next step. Use when a meeting ends with talk but no movement.
compatibility: Glassy capabilities and prerequisites are stated in this card; check the running instance before acting.
metadata:
  status: draft
  family: meetings-decisions
  works_with: cloud,self-host
  requires: agent-optional
  capabilities: notes,decisions,calendar,people,listen
  time_minutes: "15"
  risk: medium
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-30"
---
# Meeting to movement

## Promise
Everyone can see what was decided, who is doing what, and when we will look again.

## For
A solo worker or group whose meetings produce vague follow-through. If there is no real meeting or decision, do not manufacture one for a demo.

## Works with
Cloud or self-host for notes and decisions. Assigning other people requires a self-host People setup, sharing, and appropriate reach.

## Where in Glassy
Listen · Notes · Decisions · Calendar · Today · People

## Choose your way
| Situation | Route |
|---|---|
| Solo or no People setup | Record your own next action and reminder |
| Group with sharing/assign permission | Share the outcome and assign accepted jobs |
| A choice is unresolved | Ask a decision with labeled consequences before assigning |
| Agent assists | Agent drafts the record; humans confirm decisions and assignments |
| You recorded the meeting with Listen | Start from the Listen note; the agent reads what was said and what you wrote, in time order |

**Default:** use the shortest safe route that produces the promised artifact. Ask only for missing context that changes feasibility, safety, or route; do not infer user types.

## Before you start
1. Real notes or a short account of what happened, or a Listen recording of the meeting with your notes beside it. Record only with everyone's agreement.
2. The actual decision, open choices, and candidate actions.
3. For other people: correct seats, sharing, and agent reach.

## The loop
1. **Notes → write the meeting outcome first.** Separate observed discussion from your interpretation.
2. **Decide → record each decision or create a review for an unresolved choice.** Include consequences.
3. **Actions → give each accepted action an owner and next check.** Do not volunteer absent people.
4. **Calendar/Today → add only requested reminders or assignments.** Use proposal-first behavior where available.
5. **Share → give participants access to the same outcome record.** Check acceptance requirements.
6. **Verify → read the note, decision outcome, and assignments back.** Link them for the next meeting.

## You end with
Outcome note · decisions or open review · accepted actions/owners · optional reminder · next-review link.

## Customize
- Use a short outcome/decision/action template.
- Choose the review cadence and who needs access.
- Keep uncertain ownership unassigned until accepted.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when
A participant can read one record and say what changed, what they own, and when it will be reviewed.

## Variants
- **Solo:** one action and one reminder.
- **Group:** shared record plus accepted assignments.
- **Text-only:** no board is required; the linked record is enough.
- **From a Listen recording:** the outcome note links the recording and gives the time where each decision was made, so anyone can play the moment back. Quote what people said only with their agreement.

## If it didn't work
- **Nobody accepted the job:** leave it proposed; do not mark it assigned.
- **The decision is still contested:** use a review, not a fake decision log.
- **A reminder/event was not requested:** remove only the probe item you created, or leave it disclosed if removal needs the owner.

## Do not
- Do not assign work to someone who has not accepted the premise.
- Do not hide an unresolved decision in task language.
- Do not share private notes merely because a group exists.

## Agent prompt
When an agent participates, use [prompt.md](prompt.md). It must preserve the owner's choices, verify artifacts, respect approval boundaries, and clean up test items.

## Evidence
See [TESTED.md](TESTED.md). This is a source-reviewed draft, not a demonstrated outcome.
