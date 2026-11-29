---
name: weekly-group-check-in
description: Ask a group the same question on a schedule and gather answers on one shared board. Use when a household, club, or team needs a recurring pulse without another status meeting.
compatibility: Check the running Glassy capabilities, People/seat setup, permissions, and sync support before acting.
metadata:
  status: draft
  family: household-family
  works_with: self-host
  requires: seat-pack,direct-sharing
  capabilities: people,checkins,boards,calendar,notifications
  time_minutes: "20"
  risk: medium
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---
# The weekly group check-in

## Promise
Everyone gets the same useful question, and I can read the answers together.

## For
A group admin or coordinator who repeatedly collects availability, plans, wins, or blockers. Use a one-time group decision instead when the goal is a single choice.

## Works with
Self-hosted Glassy with People. The creator must be allowed to share directly; acceptance-required or no-sharing settings do not support this loop.

## Where in Glassy
People · Check-ins · Today · Shared board · Notifications

## Choose your way
| Situation | Route |
|---|---|
| One recurring group question | Create one scheduled check-in |
| Creator needs share acceptance | Ask an admin to adjust the model or have a direct-sharing creator own it |
| People use different devices | Let answers arrive on their own Today; read the shared board together later |
| You need a decision, not a pulse | Use ask-the-group with an explicit decision rule |

**Default:** choose the smallest fresh fixture that proves the stated outcome. Ask only for missing context that changes feasibility, safety, or route; do not infer roles or identity.

## Before you start
1. A self-host People setup and a real group.
2. One question people can answer briefly.
3. A day/time/timezone and a creator who shares directly.

## The loop
1. **People → choose the audience.** Use Everyone or a named group that matches the real membership.
2. **Check-in → write one neutral question.** Examples: what is on your week, what is blocking you, what should we plan together.
3. **Schedule → set cadence, day, time, and timezone.** Start with one occurrence, not a long unattended series.
4. **Run → let the question reach the group.** Each person answers from their own space; nobody impersonates them.
5. **Board → read the answers together.** The shared canvas gathers each run, newest first, with a bounded recent history.
6. **Act → turn one answer into an accepted assignment or group decision when needed.** Do not treat a check-in answer as consent by default.
7. **Verify → confirm the schedule, audience, first answers, and board.** Clean up the test check-in only through the intended owner path.

## You end with
One scheduled check-in · one audience · a shared answer board · first-run answers · one chosen follow-up if needed.

## Customize
- Choose cadence, labels, and audience.
- Keep one question per check-in.
- Offer a short text answer; no voice, video, or live meeting is required.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when
The intended group receives one scheduled question, answers appear on the shared board, and you can show what follow-up resulted.

## Variants
- **Household:** plans and logistics.
- **Team:** blockers and weekly priorities.
- **Club/community:** attendance, needs, and volunteer gaps.

## If it didn't work
- **Creation is refused:** check the creator’s sharing mode; direct sharing is required.
- **Someone is missing:** inspect group membership rather than sending duplicate questions.
- **The board is hard to read:** shorten the question and answers; do not add more widgets.

## Do not
- Do not use a check-in as surveillance or a popularity score.
- Do not infer consent to a job or publication from a check-in answer.
- Do not start a recurring fixture and leave it running after a test.

## Agent prompt
Use [prompt.md](prompt.md) whenever an agent participates. The agent acts under its own named identity, respects People/reach/approval boundaries, reads back every artifact, and accounts for cleanup.

## Evidence
See [TESTED.md](TESTED.md). This is a source-reviewed draft. No multiuser or paired-instance run is claimed.
