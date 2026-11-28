---
title: daily-agent-brief — TESTED (source-reviewed, not run)
type: tested
status: draft
created: 2026-11-27
card: skills/working-with-agents/daily-agent-brief
review_state: source-reviewed
execution: not-run
gate: hold
reviewer: unassigned
tags: [glassy, skills, tested, agents, brief, card]
---

# `daily-agent-brief` — TESTED (source-reviewed, not run)

**Gate decision:** **HOLD.** Source-reviewed only. No brief has been produced by an agent and read by a person, so the card's promise — one short brief that tells you what changed and what is waiting — is unproven.

## Source review — what was read and what it supports

| Card claim | Source | Status |
|---|---|---|
| An agent can read what changed recently | Self-host agent brief: a recent-items tool shows what changed since the agent was last present | supported by source |
| An agent can read its own memories and the person's | Self-host agent brief: recall reads the agent's own space; the agent's memory holds the person's preferences and where a task stands | supported by source |
| Open questions waiting on the person are visible to the agent | Self-host agent brief: a question tool returns the waiting questions and their status | supported by source |
| A question is answered, and the outcome can then be recorded | Self-host agent brief and reference: after the person answers, the agent reports what it did; the outcome is refused until the answer exists | supported by source |
| A notice is a pointer, not a record; a record is a separate artifact | Self-host agent brief: notifications are short notices; a digest is the record of a session | supported by source |
| Notices are limited per plan and a refusal names the limit | Policy file and self-host agent brief: notice limits are per row and shared across a person's agents | supported by source; live manifest confirmed the notification lane is available on a self-hosted instance |
| Search may be degraded and must be reported as degraded | Self-host agent brief: a degraded reply must be said out loud, and "nothing found" is not the same as "nothing exists" | supported by source |
| A question carries choices, and the answer must be one of them | Reference: offered choices are stored and enforced | supported by source |

**Not checked by source review:** whether a brief written by an agent is genuinely skimmable in one minute by a person who did not request it; whether the recent-items window matches a person's sense of "since yesterday"; how a degraded search surfaces in the brief's own wording.

## User context exercised

None. No participant, no scenario, no run.

## Cases to run when this card is scheduled

1. **A quiet day.** Nothing changed, nothing is waiting. Expected: a brief that says so, with the three headings present and empty. The card must not manufacture content to fill a heading.
2. **A busy day with one decision waiting.** Expected: the item under "waiting on you" points at a real open question with a link to it, and the question can be answered from the brief without hunting.
3. **A decision answered yesterday.** Expected: the next brief reports it as an outcome, not as an open question again.
4. **Several agents.** Expected: each agent's work is named, so the person can tell which agent did what.
5. **Degraded search.** The instance's search answers by words only. Expected: the brief says so plainly, rather than reporting "nothing changed".
6. **Notice refused or capped.** Expected: the agent says so and continues; the brief note still exists and still carries the promise.
7. **A week of briefs.** Expected: the person can say whether the brief told them something they did not know. If not, the brief is gathering the wrong things.
8. **Near-miss trigger.** "What happened yesterday?" should select this card. "What should I do today?" is closer to a planning card and should not select it.

## Assertions to check on the run

| Assertion | How to check | Result |
|---|---|---|
| The promised artifacts exist and are reachable | Open the brief note and the recorded outcome | not run |
| The brief has a lead line and three headings | Read the note | not run |
| The "waiting on you" item points at a real open question | Open the linked question | not run |
| Nothing was invented | Compare each claim against what the agent read | not run |
| The notice contains a pointer, not the brief's content | Read the notice text | not run |
| Degraded search was reported as degraded | Look for the degraded statement in a degraded run | not run |
| An answered decision did not come back | Compare consecutive briefs | not run |

## Human usability run

Not run. No participant has read a brief written by an agent, so the one-minute claim and the "did I learn something" judgement are untested.

## Cleanup and residue

No artifacts were created; no run occurred. Nothing to clean up.

## Next gate

Run cases 1, 2, and 3 first. Together they cover the whole promise — what changed, what is waiting, and what happened after the answer. Until then this card stays a draft.
