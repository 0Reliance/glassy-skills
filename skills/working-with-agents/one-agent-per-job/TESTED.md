---
title: one-agent-per-job — TESTED (source-reviewed, not run)
type: tested
status: draft
created: 2026-11-27
card: skills/working-with-agents/one-agent-per-job
review_state: source-reviewed
execution: not-run
gate: hold
reviewer: unassigned
tags: [glassy, skills, tested, agents, evaluation, card]
---

# `one-agent-per-job` — TESTED (source-reviewed, not run)

**Gate decision:** **HOLD.** Source-reviewed only. No comparison has been run, so the card's central claim — that the split can be judged on one's own work — is unproven, and its list of reasons to split or not split is a hypothesis rather than a finding.

## Source review — what was read and what it supports

| Card claim | Source | Status |
|---|---|---|
| Each agent needs its own key, and two agents sharing one cannot be told apart | Self-host agent brief: one agent, one key; if agents share a key, Glassy cannot tell their work apart | supported by source |
| The number of keys a person may hold is set per instance and plan, and turning one off frees a place | Policy file and key service: the cap counts only active, unrevoked, unexpired keys | supported by source; live manifest confirmed the rule published |
| Different jobs can need different scopes, so one key cannot be right for both | Key service: a key is minted with a scope, read-only or full | supported by source |
| A publishing job needs its own key and its own trust | Product source: the per-key publish setting belongs to a named key | supported by source |
| An agent's memory accumulates understanding across sessions | Self-host agent brief: the agent's memory holds the person's preferences and where a task stands | supported by source |
| Agents can be given work to pick up and run | Product source: dispatch connections and an activity record exist per agent | supported by source; live manifest confirmed the dispatch catalogue is published |
| The activity record shows what each agent did | Product source: the agents page records what an agent wrote, asked, and called | supported by source |

**Not checked by source review:** whether the three scoring questions (corrections, interruptions, rework) can be judged consistently by one person across two runs; whether the same-key sequential variant is a fair substitute when the key cap prevents a parallel test; how long a fair test needs for a job that occurs weekly.

## User context exercised

None. No participant, no scenario, no run.

## Cases to run when this card is scheduled

1. **The comparison, run properly.** One real job, the same material, both setups, the same scoring questions. Expected: a written comparison in the card's order — corrections, then interruptions, then rework.
2. **A general agent that wins.** A job where the split loses. Expected: the card recommends keeping one agent, records the reason, and the extra key is turned off. This case matters most — the card must not read as a case for splitting.
3. **A blocked job.** One job genuinely blocks another. Expected: splitting that job out is recommended, and the rest stays with the general agent.
4. **Different access per job.** Two jobs need different scopes. Expected: the split is forced by the keys, the comparison is skipped, and the reason is recorded.
5. **A key-cap-limited test.** The manifest's cap prevents holding both keys at once. Expected: the sequential same-key variant is used, and the notes say plainly that this weakens the comparison.
6. **An unfair comparison, caught.** The two runs use different material. Expected: the agent flags the comparison as inconclusive rather than reporting a result.
7. **Extra key removal.** The unused key is turned off. Expected: the slot is freed and the reason is recorded.
8. **Near-miss trigger.** "Should I build an agent team?" should select this card. "Set up a second agent for research" is a setup request and should route to the desk card.

## Assertions to check on the run

| Assertion | How to check | Result |
|---|---|---|
| The promised artifacts exist and are reachable | Open the job sentence, both outputs, the comparison, the decision | not run |
| The two runs used the same material and effort | Compare the inputs | not run |
| The scoring questions were applied identically | Read both score sets | not run |
| The comparison follows the card's order | Read the comparison | not run |
| A general-agent win leads to "no change" | Read the recorded decision | not run |
| An unfair comparison was called inconclusive | Read the comparison's conclusion | not run |
| No key was created beyond the plan's cap | Compare the key list against the manifest | not run |
| No agent used a scope above the rung the card assigned | Review each agent's scope | not run |

## Human usability run

Not run. No participant has run a two-setup comparison on their own work, so whether the scoring questions are usable by a non-expert is unknown.

## Cleanup and residue

No artifacts were created; no run occurred. Nothing to clean up.

## Next gate

Run cases 1, 2, and 5 first. Case 2 is the important one: a card that recommends keeping one general agent when that is the answer is the only kind of comparison worth trusting. Until then this card stays a draft.
