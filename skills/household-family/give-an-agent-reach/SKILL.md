---
name: give-an-agent-reach
description: Choose whether an agent may share, assign, notify, and ask a group, or also help administer People. Use when an agent needs group capabilities without becoming a person.
compatibility: Check the running Glassy capabilities, People/seat setup, permissions, and sync support before acting.
metadata:
  status: draft
  family: household-family
  works_with: self-host
  requires: seat-pack,admin,agent
  capabilities: people,agents,reach,admin,activity,decisions
  time_minutes: "25"
  risk: high
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---
# Give an agent reach

## Promise
My agent can do the group work I chose, as itself, with the boundaries and audit trail intact.

## For
An admin deciding how a named agent may help several people on one self-hosted Glassy. This is not a general write-key or cloud-agent setup card.

## Works with
Self-hosted Glassy with People. Reach can be granted to a member’s named key; admin reach only to an admin’s own key. The agent never signs in as a person.

## Where in Glassy
People · Agents · Agent keys · Activity · Decisions

## Choose your way
| Situation | Route |
|---|---|
| Agent needs share/assign/ask/notify/check-in | Grant reach only |
| Admin agent manages groups/invites/setups/devices | Grant admin reach to the admin’s own key |
| Owner stops being admin | Admin reach ends; review what remains |
| Agent needs admin creation/export/permanent deletion | It asks; an admin decides and performs the action |

**Default:** choose the smallest fresh fixture that proves the stated outcome. Ask only for missing context that changes feasibility, safety, or route; do not infer roles or identity.

## Before you start
1. A named key and its actual owner.
2. The exact group jobs the agent needs and the refusal boundaries.
3. An admin who can change reach and review activity.

## The loop
1. **Inventory → list the people, groups, and current keys.** Do not infer reach from a key’s name.
2. **Scope → choose reach or admin reach.** Reach supports group work; admin reach adds the admin tool family only for an admin’s key.
3. **People → Agents → grant the selected reach.** Record which admin approved it and why.
4. **Test → perform one harmless allowed action as the agent.** Use a made-up group fixture and name the member who asked.
5. **Refuse → try one action outside the grant.** Confirm the refusal explains what an admin must allow.
6. **Audit → read the activity entry.** It names the agent and on whose behalf it acted; the agent never becomes a member or sets a PIN.
7. **Review/revoke → remove reach when the work ends and verify the refusal.** Admin reach ends if the key owner stops being admin; an explicitly removed base reach stays removed until re-granted.

## You end with
Named key with deliberate reach · one allowed fixture action · one refused out-of-scope action · audit record · revocation evidence.

## Customize
- Start with reach; admin reach is a separate decision.
- Use read-only evaluation before write/reach where practical.
- Set key expiry and a named owner for review.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when
The agent can perform the intended group action, is refused outside it, and the activity log shows agent and requesting/admin identity.

## Variants
- **Reach:** list, share, assign, notify, ask, schedule, and permitted events.
- **Admin reach:** invites, groups, setups, seats, devices, settings, and audit.
- **Human-only decisions:** making an admin, closed-account download, and permanent deletion remain requests to an admin.

## If it didn't work
- **Reach fails:** inspect the key’s current grant and owner, not the agent’s claim.
- **Admin reach is offered for a member key:** refuse it; only an admin’s key can hold it.
- **A high-impact tool returns a request rather than completion:** that is the intended human gate.

## Do not
- Do not grant admin reach to a member’s key.
- Do not let the agent act as a person, set a PIN, or grant itself reach.
- Do not leave reach active after the fixture without an explicit keep decision.

## Agent prompt
Use [prompt.md](prompt.md) whenever an agent participates. The agent acts under its own named identity, respects People/reach/approval boundaries, reads back every artifact, and accounts for cleanup.

## Evidence
See [TESTED.md](TESTED.md). This is a source-reviewed draft. No multiuser or paired-instance run is claimed.
