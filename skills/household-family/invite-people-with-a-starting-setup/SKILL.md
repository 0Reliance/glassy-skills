---
name: invite-people-with-a-starting-setup
description: Invite people to a self-hosted Glassy with deliberate options, groups, and an optional starting look and board. Use when several people will work in the same appliance.
compatibility: Check the running Glassy capabilities, People/seat setup, permissions, and sync support before acting.
metadata:
  status: draft
  family: household-family
  works_with: self-host
  requires: seat-pack,admin
  capabilities: people,invites,groups,setups,boards
  time_minutes: "30"
  risk: high
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---
# Invite people with a starting setup

## Promise
Each person joins with the access and starting page I intentionally chose.

## For
An admin setting up a household, club, team, or small organization on one self-hosted Glassy. A workspace label alone is not membership, and no built-in family roles are assumed.

## Works with
A self-hosted Glassy with enough licensed seats and an admin. People appears once multiple seats or members exist. Each invite is single-use and time-limited.

## Where in Glassy
People · Invites · Groups · Starting setups · Shared screens

## Choose your way
| Situation | Route |
|---|---|
| First person joins | Create one invite with only the needed options |
| Several people share a starting shape | Save one admin-made setup and apply it by choice |
| Someone uses a shared device | Enable that option and let them choose their own PIN |
| An admin agent helps | Give it admin reach for this task and verify the audit record |

**Default:** choose the smallest fresh fixture that proves the stated outcome. Ask only for missing context that changes feasibility, safety, or route; do not infer roles or identity.

## Before you start
1. A self-host seat pack with room for the invite; an open invite holds a seat.
2. The person’s sharing, supervision, and shared-device choices, discussed with them.
3. Optional: a setup saved from a person’s current look and one board. The product ships with no preset roles or boards.
4. For agent-created links, the address people actually use must be configured.

## The loop
1. **People → name the group and any real subgroups.** Use names your people already use.
2. **Setup → create or save a starting setup only if it helps.** A look and optional board copy are included; personal data and credentials are not.
3. **Invite → choose member/admin, sharing mode, supervision, shared-device eligibility, groups, and setup.** Keep the last-admin safeguard in view.
4. **Invite → create a one-time code or link.** Send it through a channel you already trust; never choose the person’s password for them.
5. **Join → let the person choose their password or PIN.** A shared-device join signs in on the shared device, not automatically on the current one.
6. **Verify → confirm their options, groups, setup, and welcome note.** Check the seat count and activity record.
7. **Close → withdraw unused invites and record what remains.** Do not delete accounts to make the test tidy.

## You end with
Named group/groups · optional reusable starting setup · one invite · one correctly joined member · current seat/audit evidence.

## Customize
- Use direct sharing, acceptance-required sharing, or no sharing per person.
- Keep admin visits opt-in, visible, time-limited, and logged.
- Let each person keep their copied board when a setup is reapplied.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when
The invited person can sign in as themselves, sees the intended setup, and has only the options and groups you chose.

## Variants
- **Single member:** one invite, no custom group beyond Everyone.
- **Shared device:** PIN route with its own lockout controls.
- **Agent-assisted:** the agent creates the invite as itself and returns the join link without acting as the person.

## If it didn't work
- **No People entry:** check the seat pack and whether more than one person/seat exists.
- **Invite link points at the wrong address:** correct the configured public/app address before creating another.
- **Setup was deleted:** joining continues and the activity log records the skipped setup.

## Do not
- Do not share one account among people.
- Do not infer family roles or create kid/teen/adult categories by default.
- Do not let an agent make someone admin, download a closed account, or delete for good; those remain human decisions.

## Agent prompt
Use [prompt.md](prompt.md) whenever an agent participates. The agent acts under its own named identity, respects People/reach/approval boundaries, reads back every artifact, and accounts for cleanup.

## Evidence
See [TESTED.md](TESTED.md). This is a source-reviewed draft. No multiuser or paired-instance run is claimed.
