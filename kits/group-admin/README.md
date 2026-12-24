# Group admin

**Status: draft.** The cards below are draft workflows and this kit has not been run end to end as a kit. A kit does not make a draft proven, and nothing here claims a personal outcome that has not been observed.

This kit describes a **situation**, not a kind of person: you are setting up or administering a small group — a household, a club, a small team — inside Glassy, and you need the invitations, the recurring check-in, the jobs with owners, and the group decisions to actually work.

## Use this when

- You are the one who brings people in: invitations, groups, sharing rules, starting setups.
- You want a recurring check-in that gathers answers onto one shared board.
- You want a job to have a person, a due time, and a visible completion.
- You want group decisions resolved by a rule you chose in advance, not by whoever answers first.

## Confirm the current context

- **People** — how many, and do you have the seats and the People capability for them?
- **Environment** — a licensed self-host Glassy, or cloud seats? People capabilities differ between them.
- **Admin** — who is the admin, and should anyone else be? Admin-only choices stay with a human.
- **Visibility** — what must the group never see, and does that include the shared display?
- **Devices** — will anyone use a shared screen, and does it need a PIN?

## The cards, in order

1. **[Invite people with a starting setup](../../skills/household-family/invite-people-with-a-starting-setup/SKILL.md)** — each person joins with the intended look, groups, options, and an optional board copy. *Artifact: one starting setup and one person who joins correctly.*
2. **[The weekly group check-in](../../skills/household-family/weekly-group-check-in/SKILL.md)** — one recurring question gathers answers onto one shared board. *Artifact: one scheduled check-in with answers visible.*
3. **[Ask the group](../../skills/household-family/ask-the-group/SKILL.md)** — a question resolves by first answer, unanimity, majority, or one decider with advisers. *Artifact: one group question with a recorded rule and its result.*
4. **[Assign it and let Today carry it](../../skills/household-family/assign-it-and-let-today-carry-it/SKILL.md)** — a job gets a person, a due time, and a reminder, with completion visible. *Artifact: one assignment with a visible completion.*

## Prerequisites

- A Glassy with People capabilities and enough seats for the group — self-host or cloud seats as available to you.
- A named human admin. Admin choices are not delegated to an agent.
- One check-in question worth asking and one job worth assigning. Start with two, not ten.
- Freshly made-up data for testing the setup. Do not rehearse invitations on real people.

## The combined artifact

One starting setup each member can join, one board carrying a recurring check-in with at least one answered entry, one group question with a resolution rule recorded in advance, and one assignment showing a person, a due time, and a completion.

## Options and access

- **No-agent base:** all four cards are human-administered. No agent is required to invite, check in, ask, or assign.
- **Agent route, later:** an agent may act as itself inside the group. See [give an agent reach](../../skills/household-family/give-an-agent-reach/SKILL.md) — admin-only choices still go to a human admin.
- **Shared display:** one board on a common screen, nothing else from the workspace. See [the shared screen](../../skills/household-family/shared-screen/SKILL.md) for the PIN and shared-device limits.
- **Reduced version:** one member, one question, one job.
- **Reading load:** the check-in board is meant to be readable at a glance; ask for fewer questions per round.

## What not to add yet

- Do not enable a shared screen before one check-in has run and you know who can see the device.
- Do not give an agent admin rights. Reach is not administration — the refusal cases are part of the card.
- Do not invite more people than you have seats for, and do not invite everyone at once.
- Do not set the decision rule after asking the question. Choose the rule first.

## First proof

One member joins through the starting setup without manual fixing, one check-in answered on the shared board, one group question resolved under the rule you chose beforehand, and one assignment visible with a due time and a completion.

If a member had to be "fixed" after joining, the starting setup is not finished — that is the first thing to correct.

## Starter templates for this kit

Ready structures you can keep and share with your group (each includes `TEMPLATE.md`, `example.md`, a responsive `board.html`, `prompt.md`, and `TESTED.md`):

- **[Family home hub](../../templates/family-home-hub/README.md)** — one shared starting board for tonight's dinner, this week's schedule, active jobs, and next check-in while everyone's personal workspace stays private.
- **[Weekly family check-in](../../templates/weekly-family-checkin/README.md)** — one Sunday question gathering highlights, ride/help asks, and dinner votes onto one board.
- **[Family meal plan and chores](../../templates/family-meal-and-chores/README.md)** — weekly dinners beside Today-assigned jobs and a kitchen-screen-ready checklist.

## Studio run, 2026-12-23

Exercised on a self-hosted test Glassy (Glassy 2.82.2) with a made-up four-person household: three
groups (`Fenton Family`, `Parents`, `Kids & Chores`), five shared boards with restricted `Parents`
isolation verified, one recurring Sunday check-in answered by all four seats, five native Today
assignments (one completed), one logged-out kitchen wall display checklist, one saved starting
setup, and two scoped agent keys (`reach` vs. `admin reach`). Not yet run by a real household on
their own data.

Back to [kits](../README.md).
