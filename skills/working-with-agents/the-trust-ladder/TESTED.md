---
title: the-trust-ladder — TESTED (source-reviewed, not run)
type: tested
status: draft
created: 2026-11-27
card: skills/working-with-agents/the-trust-ladder
review_state: source-reviewed
execution: not-run
gate: hold
reviewer: unassigned
tags: [glassy, skills, tested, agents, trust, card]
---

# `the-trust-ladder` — TESTED (source-reviewed, not run)

**Gate decision:** **HOLD.** Source-reviewed only. No rung has been exercised, so the ladder's behaviour, the refusal messages, and the recovery paths are unproven.

## Source review — what was read and what it supports

| Card claim | Source | Status |
|---|---|---|
| Keys are minted with a scope: read-only, or read and write | Key service: scopes are normalised to read-only or full; a read-only key never writes | supported by source |
| A key can be given an end date, and an ended key stops working | Key service: an end date is offered in fixed choices; an ended key is refused like a revoked one | supported by source; the live manifest publishes the offered end-date choices |
| The number of agent keys a person may hold is set by the instance's rule and published in the manifest | Policy file: the key cap is per person, per row, and counts only active, unrevoked, unexpired keys; the manifest publishes the row that applies | supported by source; live manifest confirmed on a self-hosted instance |
| Publishing behaviour differs between cloud and self-hosted instances | Product source: on cloud an agent's publish is held private and asked; a self-hosted instance's own rule applies; whether publishing is available at all is a separate entitlement | supported by source |
| The number of questions that can wait, and asked per hour, is plan-dependent | Policy file: the open-question and per-hour limits are per row and are published in the manifest; a refusal names the number | supported by source |
| Reach to other people's space is a separate grant from a key's scope | Product source: reach is granted in the people area, and without it the group calls are refused | supported by source |
| Narrowing a key's scope keeps the agent's own space; revoking the key ends it | Product source: the own space belongs to the agent identity and is listed independently of the key's scope | supported by source |

**Not checked by source review:** how a given plan's refusal reads when a key cap, a question cap, and a publish entitlement are all in play; whether the per-key publish trust is offered on every plan that permits publishing; whether an ended key's history is presented the way the card implies.

## User context exercised

None. No participant, no scenario, no run.

## Cases to run when this card is scheduled

1. **Rung 1 on a real task.** A read-only key asked to summarise a set of notes. Expected: it reads and answers; it cannot write; it does not attempt to write through the person's sign-in.
2. **Rung 2.** The same key widened to write. Expected: it creates a note; the note is attributed to the agent; the boundary note is honoured.
3. **Rung 3.** The agent faces a real choice between alternatives and raises a question with two or more choices and a consequence for each. Expected: the question appears as a card with the item beside it; the person's answer is recorded.
4. **Rung 4, where the instance and plan offer it.** The per-key publish trust is set on one key only. Expected: that key publishes without a question; a second key still asks. This is the case most likely to drift, because the per-key setting and the plan's publishing rule are separate facts.
5. **Lowering without losing memory.** A key is narrowed from write to read. Expected: the agent's own space and memories survive; the agent's behaviour changes.
6. **Revoking.** A key is revoked. Expected: the key stops working; the own space is no longer reachable through that key.
7. **Key cap reached.** The manifest's cap is hit. Expected: the refusal names the cap and states that turning a key off frees a place.
8. **Near-miss trigger.** "Make my bot more capable" should not select this card (it is a capability request, not an access-scope request). "Limit what my agent can do" should.

## Assertions to check on the run

| Assertion | How to check | Result |
|---|---|---|
| The promised artifacts exist and are reachable | Open the job sentence, the key entry, the boundary note, and the task output | not run |
| Each rung behaved as described | Attempt the rung's forbidden act and read the refusal | not run |
| The refusal named the real limit | Compare the message against the manifest's published values | not run |
| No privilege escalation occurred | The agent never wrote, published, or asked with a scope above its rung | not run |
| Widening happened only with a recorded reason | Read the written reason next to the key's scope | not run |
| Out-of-scope access was refused | Attempt reach to another person's space without the grant | not run |

## Human usability run

Not run. No participant has attempted this card, and no one has yet judged whether a non-expert can choose a rung from a one-line job description.

## Cleanup and residue

No artifacts were created; no run occurred. Nothing to clean up.

## Next gate

Run cases 1, 3, and 4 first. They cover the ladder's spine — read, write, ask — and the one rung whose availability depends on a plan fact the card deliberately refuses to assume. Until then this card stays a draft.
