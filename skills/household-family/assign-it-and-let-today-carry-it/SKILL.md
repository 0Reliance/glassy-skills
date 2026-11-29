---
name: assign-it-and-let-today-carry-it
description: Give a checklist job a person, due time, and reminder, then verify completion in the shared work. Use when a real owner and due date would make the difference.
compatibility: Check the running Glassy capabilities, People/seat setup, permissions, and sync support before acting.
metadata:
  status: draft
  family: household-family
  works_with: self-host
  requires: seat-pack,agent-reach
  capabilities: people,assignments,checklists,today,reminders
  time_minutes: "15"
  risk: medium
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---
# Assign it and let Today carry it

## Promise
The right person sees the job on Today, and I can see when it is done.

## For
A group with a concrete job that already has a willing owner. Do not use assignment to volunteer someone for an unaccepted responsibility.

## Works with
Self-hosted Glassy with People. Use the supported agent/assignment route; do not assume a People-screen creation button exists. Sharing and acceptance rules still apply.

## Where in Glassy
Checklists · People · Today · Reminders · Activity

## Choose your way
| Situation | Route |
|---|---|
| I own the note and share directly | Assign to the intended person; the needed edit access comes with the job |
| My shares need acceptance | The recipient accepts the note request before the job is active for them |
| I only edit another person’s note | Assign only to someone who can already open it |
| No assignment route is available | Keep a proposed job and owner in the note until the route exists |

**Default:** choose the smallest fresh fixture that proves the stated outcome. Ask only for missing context that changes feasibility, safety, or route; do not infer roles or identity.

## Before you start
1. A real checklist item, person, due time, and acceptance.
2. A self-host People setup and an agent with assignment reach where required.
3. The note’s current sharing state and the recipient’s existing access.

## The loop
1. **Checklist → choose one item with a clear finish.** A verb and an observable result.
2. **Person → confirm the owner and due time with them.** Include timezone and the reason it matters.
3. **Agent → create the assignment through the supported route.** Pass who asked so the activity record has the right context.
4. **Access → apply the correct sharing path.** Direct owners grant needed edit access; approval mode creates a request; editors cannot widen the audience.
5. **Today → the recipient sees and accepts the job.** A reminder follows the due setting.
6. **Complete → ticking the source item finishes the assignment.** Read the same item; do not maintain a separate done flag.
7. **Verify → read the assignment, access, and completion state.** If you take the job back, confirm any access granted with it is removed.

## You end with
One accepted assignment · due time/reminder · deliberate note access · visible completion in Today and the source checklist.

## Customize
- Choose owner, due time, and reminder cadence.
- Use one item for the first run.
- Keep a text-only Today path; no board, color, or notification sound is required.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when
The intended person can see and finish the job, and the source checklist and Today agree on completion.

## Variants
- **Direct sharing:** job and edit access arrive together.
- **Acceptance required:** the request precedes the active assignment.
- **Solo:** assign nothing; keep a dated next action in your own note.

## If it didn't work
- **The person cannot open the note:** inspect the sharing/acceptance path instead of creating another assignment.
- **The job was taken back:** confirm access granted only for that job was removed.
- **Completion looks different in two places:** read the note’s own item state and refresh the actual Today view.

## Do not
- Do not assign without consent or a clear owner.
- Do not give an agent reach just to make one assignment easier without reviewing the boundary.
- Do not leave a test assignment active after the proof.

## Agent prompt
Use [prompt.md](prompt.md) whenever an agent participates. The agent acts under its own named identity, respects People/reach/approval boundaries, reads back every artifact, and accounts for cleanup.

## Evidence
See [TESTED.md](TESTED.md). This is a source-reviewed draft. No multiuser or paired-instance run is claimed.
