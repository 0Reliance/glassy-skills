---
name: two-homes-one-operating-picture
description: Choose which notes, documents, calendars, and decisions travel between your home and hosted Glassy while local keys and limits stay local. Use when you work in both places.
compatibility: Check the running Glassy capabilities, People/seat setup, permissions, and sync support before acting.
metadata:
  status: draft
  family: household-family
  works_with: cloud,self-host
  requires: two-instances,cloud-sync
  capabilities: cloud-sync,notes,documents,calendar,reviews,search
  time_minutes: "30"
  risk: high
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---
# Two homes, one operating picture

## Promise
The work I choose is available in both places, without pretending the two environments are identical.

## For
Someone with a self-hosted Glassy and a hosted account who wants continuity without sending everything everywhere. If you only use one instance, do not create a second merely for this workflow.

## Works with
A paired home/cloud setup with selective Cloud Sync. Content and supported review state can travel; public state, agent keys, notices, plan limits, and environment-specific capabilities remain local.

## Where in Glassy
Cloud Sync · Notes · Documents · Calendar · Decisions · Health/status

## Choose your way
| Situation | Route |
|---|---|
| You want selected content everywhere | Two-way sync for only those types |
| One side is the source of truth | Push or pull in the deliberate direction |
| An agent publishes from one origin | Keep that decision at the origin; answer through the synced question if supported |
| A local-only tool is needed | Run that part on the self-host and leave a portable result |

**Default:** choose the smallest fresh fixture that proves the stated outcome. Ask only for missing context that changes feasibility, safety, or route; do not infer roles or identity.

## Before you start
1. Two intended instances and a current backup/recovery point.
2. A small fresh fixture, not a restored personal library.
3. The exact sync types and direction you intend, plus what must never travel.
4. Current capability manifests on both sides.

## The loop
1. **Map → write what should live where.** Include content, comments/reviews, calendars, media, agent work, and anything explicitly excluded.
2. **Pair → configure the peer relationship and selected sync types.** Choose two-way, push, or pull deliberately.
3. **Create → make one new note and one new document on the source.** Use fresh harmless data with a unique marker.
4. **Sync → observe both items arrive on the other side.** Read their content, identity, tags, and source links; do not trust a pending queue alone.
5. **Decide → exercise a question/answer if the workflow needs it.** The origin executes the answer; local notices/limits/public state do not become universal.
6. **Boundary → verify excluded content and local-only settings stayed put.** Check public/private state independently on each instance.
7. **Close → record cursors/pending state, conflicts, and rollback.** Remove only the fresh fixture after the evidence is readable.

## You end with
Written sync map · paired selective configuration · one note and document present on both · boundary evidence · conflict/rollback record.

## Customize
- Choose content types and direction per pair.
- Keep public state and credentials environment-specific.
- Start with one note and one document before a larger corpus.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when
The selected work is readable on both instances, excluded material and local settings remain local, and you can explain which origin owns each action.

## Variants
- **Two-way:** collaborative continuity for selected work.
- **Push-only:** publish a chosen body of work to the other instance without accepting changes back.
- **Pull-only:** bring a remote body of work home.
- **Local-only capability:** perform it at home and sync the resulting note/document where appropriate.

## If it didn't work
- **The item is absent:** inspect sync selection, direction, pending state, and errors before creating a duplicate.
- **A public flag differs:** that is instance-local; decide each side explicitly.
- **Two edits conflict:** use the conflict policy and preserve evidence; do not delete the inconvenient copy.
- **Media did not follow:** check the current sync/media limits rather than promising every attachment travels.

## Do not
- Do not sync a whole personal library for a first test.
- Do not assume keys, budgets, notices, or publication sync.
- Do not treat a green connection as proof the current artifact arrived.

## Agent prompt
Use [prompt.md](prompt.md) whenever an agent participates. The agent acts under its own named identity, respects People/reach/approval boundaries, reads back every artifact, and accounts for cleanup.

## Evidence
See [TESTED.md](TESTED.md). This is a source-reviewed draft. No multiuser or paired-instance run is claimed.
