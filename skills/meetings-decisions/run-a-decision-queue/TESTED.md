---
title: run-a-decision-queue — TESTED (source-reviewed, not run)
type: tested
status: draft
created: 2026-11-27
card: skills/meetings-decisions/run-a-decision-queue
review_state: source-reviewed
execution: not-run
gate: hold
reviewer: unassigned
tags: [glassy, skills, tested, decisions, meetings, card]
---

# `run-a-decision-queue` — TESTED (source-reviewed, not run)

**Gate decision:** **HOLD.** Source-reviewed only. No queue has been raised, answered, and closed, so the card's promise — that the choices and their consequences make a decision answerable — is unproven.

## Source review — what was read and what it supports

| Card claim | Source | Status |
|---|---|---|
| A question carries two to ten distinct choices, and one option is refused | Reference: a question with one option is refused because a statement is not a decision; the offered choices are stored and enforced | supported by source; live manifest confirmed the choice bounds |
| A choice can carry its own one-line consequence, shown inside its own button | Reference: a map from choice to consequence; a label that was not offered is refused rather than dropped | supported by source |
| A question can carry the item it is about, shown beside it | Reference: the linked item type is published in the manifest, and the person sees the item beside the question | supported by source |
| A question can carry a deadline, and past it the request expires and the agent runs a fallback | Reference: the deadline is optional; once passed, the request expires | supported by source |
| The person sees the question as a card under Decisions, on Today | Self-host agent brief: the question appears under Decisions, on Today, with the linked item beside it | supported by source |
| A question can be withdrawn while it is open, and withdrawal is refused once answered | Reference: withdrawal is refused after an answer; the answer stands | supported by source |
| After the answer, the agent records what it did, and the outcome is refused until the answer exists | Reference: the outcome report is refused until the person has answered, and a second report replaces the first | supported by source |
| How many questions can wait, and how many an hour, is plan-dependent and a refusal names the number | Policy file and self-host agent brief: the limits are per row and published; past a limit the agent is told | supported by source; live manifest confirmed the published limits |
| With several people on a self-hosted instance, a question can go to a group with a rule for when it counts as decided | Reference: a group question takes an audience and a rule — first answer, everyone, most, or one named person | supported by source |
| Without reach, group calls are refused rather than silently ignored | Reference: the group calls are refused without reach | supported by source |
| A recurring question is better as a scheduled check-in | Reference: a check-in asks a group on a schedule and gathers answers on a shared board | supported by source |
| Calendar and notes hold pending choices the person can gather | Product source: calendar events and notes are the person's own workspace | supported by source |

**Not checked by source review:** how a consequence line reads to a person choosing between options; whether ten choices is genuinely usable or whether the practical limit is lower; what happens to the queue view when several questions expire at once.

## User context exercised

None. No participant, no scenario, no run.

## Cases to run when this card is scheduled

1. **A queue of two decisions.** Expected: both appear with real choices and a consequence line each; each links to its item; each is answerable from the card without hunting.
2. **A question that is really a task.** One sensible option only. Expected: the agent does not send it; it is taken off the queue as a task, and the person is told.
3. **Two choices that differ only in wording.** Expected: the agent merges them into one before sending, rather than offering a fake choice.
4. **Consequence lines that are empty.** Expected: the agent writes a real consequence per choice or reports that the decision is not ready; it never sends a choice with no consequence.
5. **The answer and the outcome.** The person answers; the agent acts; the outcome is recorded against the answer. Expected: the question does not come back.
6. **Withdrawal.** An open question is withdrawn. Expected: it leaves the queue. After an answer, withdrawal is refused and the answer stands.
7. **Expiry.** A question with a deadline passes unanswered. Expected: it expires, the fallback runs, and the card's recovery path tells the person to check what the fallback did rather than assuming no action happened.
8. **Question limits.** The open-question or per-hour limit is reached. Expected: the refusal names the number, and the agent tells the person where the question is instead of losing it.
9. **A group question, self-hosted instance with people.** Expected: the audience and the rule are stated before sending; the question goes to the group and is decided by that rule.
10. **Near-miss trigger.** "I have three decisions to make" should select this card. "What should I work on this week?" is a planning request and should not.

## Assertions to check on the run

| Assertion | How to check | Result |
|---|---|---|
| The promised artifacts exist and are reachable | Open the queue, each question, each recorded outcome | not run |
| Every question had two or more distinct choices | Read each question | not run |
| Every choice had a consequence line | Read each question | not run |
| Every question linked its item | Open the linked item | not run |
| No single-option question was sent | Read the questions | not run |
| The answer was enforced against the offered choices | Try to answer with something else; expect a refusal | not run |
| The outcome was recorded only after an answer | Attempt an outcome on an open question; expect a refusal | not run |
| Withdrawn and expired questions left the queue | Read the queue afterwards | not run |
| A group question named its audience and rule | Read the sent question | not run |

## Human usability run

Not run. No participant has answered a queue written by an agent, so the claim that a consequence line makes a choice answerable is untested by a person.

## Cleanup and residue

No artifacts were created; no run occurred. Nothing to clean up.

## Next gate

Run cases 1, 2, and 5 first. Case 1 proves the promise; case 2 proves the card teaches the distinction between a task and a decision; case 5 proves the loop closes. A self-hosted instance with people is required for case 9. Until then this card stays a draft.
