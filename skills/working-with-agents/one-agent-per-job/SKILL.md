---
name: one-agent-per-job
description: Decide whether one general agent or several specialists is right for your work, by running the same job both ways and comparing. Use when you are tempted to set up a team of agents, when one agent is overloaded, or when you want to check that a second agent actually earns its keep.
compatibility: Glassy cloud or self-host. Needs at least one agent that can write, and enough key slots for the comparison. How many agents you may hold is plan-dependent; check the instance's capability manifest before planning a set.
metadata:
  status: draft
  family: working-with-agents
  works_with: cloud,self-host
  requires: agent
  capabilities: agent-keys,notes,search,decisions,activity
  time_minutes: "45"
  risk: low
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# One agent per job

**Promise** — "I know whether my agents should be split up, because I compared both ways on my own work instead of assuming."

**For** — You are thinking of setting up several agents and want to know whether that is better, or you already have several and cannot tell whether the split is helping. If an agent has no name yet, start with give-your-agent-a-desk. If you want to know how much any one agent may do, use the-trust-ladder. If the question is how work is checked at the end, use hand-off-with-a-receipt.

**Works with** — our cloud, your machine, or your own server. The comparison needs two setups running the same kind of work, so it takes more than one sitting. How many agent keys you may hold at once is set by your plan and published in the manifest — check it before you plan a set. Cheapest base path: one general agent plus a written list of the work you would have split.

**Where in Glassy** — Agent keys settings · Agents page · Notes · Decisions · agent activity · the capability manifest

## The comparison, in one line

**One general agent with several jobs** versus **several agents with one job each**. Both are legitimate. The question is which one does *your* work better, and the only honest way to know is to run the same job both ways and compare.

## When one general agent is the better answer

- The work needs the same context every time, and splitting it means repeating that context.
- The jobs are different but small, and one agent can hold them all without being asked about any of them.
- You are still learning what the work involves. One agent that accumulates understanding is worth more than several that each start blank.
- Nobody is yet blocked by a queue. Splitting a queue that does not exist adds overhead and takes it away.

## When one job per agent is the better answer

- One job is genuinely blocking another, and the person is waiting on the second while the first grinds.
- Two jobs need different levels of access, so one key cannot hold them without being over- or under-permissioned.
- One job needs its own published output and its own key with the trust to publish it.
- The work is genuinely independent, so two agents can both be useful at once.

**Default:** one general agent. Split when a job is blocked, or when access differs — not because several sounds more capable.

## Choose your way

| If this is true now | Use this path |
|---|---|
| You have one agent and it is fine | Stop here. Read the "when one general agent is better" list and move on |
| One job is blocking another | Split that job out, keep the rest together |
| Two jobs need different access | Split, because one key cannot be right for both |
| You want several agents for the sake of it | Run the comparison below before you set them up |
| You already have several | Run the comparison below to find out whether it is worth it |

**Default:** the base loop. Ask only for missing information that changes which path is safe.

## Before you start

1. One real job, small enough to run twice. Not a demo — the same job, twice, on the same material.
2. Two agent keys you can use for the test, if you hold enough. Check the manifest for how many keys your plan allows.
3. A way to score the result. Default: did it need corrections, did it need me to answer questions, and did I have to redo anything.
4. A starting point you can return to. Default: keep the general agent and its memory; you can always go back to it.

## The loop

1. **Write the job down as one sentence,** and pick the setup you are unsure about. *Artifact: one sentence, one proposed split.*
2. **Run the job with your general agent.** Same task, same material, same time budget. *Artifact: one output from the general agent.*
3. **Score it on three questions.** Did the output need corrections before it was usable? Did the agent stop and ask you something it could have decided? Did you have to redo or chase anything? *Artifact: three answers.*
4. **Split only that job out,** with its own key and its own house rules, then run the same job again with the same material. *Artifact: one output from the split setup.*
5. **Score the split the same way.** Same three questions, so the comparison is like for like. *Artifact: three more answers.*
6. **Compare, in this order.** Corrections first — that is what costs you time. Then interruptions. Then rework. If the split wins on corrections but interrupts you more, the split is not free; count that. *Artifact: one comparison, written down.*
7. **Decide, and record the reason.** Keep the general agent, keep the split, or keep the split for that job only. A recorded reason means the next time this comes up you are not deciding from scratch. *Artifact: one recorded decision and reason.*
8. **Keep or remove the extra key.** An unused key still holds a slot and still has a scope. If it is not earning its place, turn it off. *Artifact: one removed or retained key.*

## You end with

One job sentence · one proposed split · two outputs of the same job · two sets of three scores · one written comparison · one recorded decision with its reason · one extra key turned off or kept.

## Customize

- **The score** — default: corrections, interruptions, rework. Add "time to usable" if you can measure it fairly.
- **How long the test runs** — default: one real occurrence of the job. Two if the job is rare and you want a fair read.
- **What stays together** — default: everything except the one job you are testing. A whole-workplace split is a big change to undo.
- **What the split agent inherits** — default: only what the job needs, written as its own short rules note.
- **When you re-test** — default: when the job changes shape, not on a schedule.
- **How you score** — default: three yes-or-no questions you answer from memory, written in a sentence each. No timers, no scores out of ten; if you cannot remember whether you corrected the output, the run is too recent to score.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

The same job has been run both ways, scored on the same three questions, and the result is written down with a reason — including the case where the general agent won and you changed nothing.

## Variants

- **A blocked job** — split only that one, leave the rest with the general agent, and re-test after a week.
- **Different access per job** — splitting is forced by the keys, so skip the comparison and just split; still record why.
- **A published output** — the publishing job gets its own key with its own trust, whatever the comparison says.
- **Several people on one Glassy** — each person's agent is its own key; the comparison still applies to splitting a person's work further.
- **You would rather not compare** — skipping the comparison is a decision too. Record it and why, and re-test if the job starts blocking something.

## If it didn't work

- **What the user sees:** the split agent asks more questions than the general one did, or duplicates what the general agent already did.
- **What to do:** the split probably took a job that was never blocked, and it lost the context the general agent had. Either give the split agent the context it needs as its own rules note, or merge it back — merging back is a valid result of this exercise.
- **You cannot hold enough keys for the test.** Lower the plan question: the manifest says how many keys you may hold. Test with the key you have by running the two setups one after the other with the same key, and say in your notes that this weakens the comparison.
- **The comparison was unfair.** The two runs used different material or different effort. Redo it with the same material, or mark the comparison inconclusive — an honest "no result" is better than a false one.

## Do not

- Assume several agents are better because they sound more capable.
- Split a queue that does not exist.
- Compare two runs on different material.
- Give every agent the same full access to hide the difference.
- Keep an extra key because setting it up felt like progress.

## Agent prompt

If an agent performs any step of this card, use [prompt.md](prompt.md). It must run the same job under both setups with the same material, score them the same way, and refuse to draw a conclusion the evidence does not support.

## Evidence

See [TESTED.md](TESTED.md). Source-reviewed against the current product documentation and a live instance's capability manifest; no run has been performed. This card stays a draft until one comparison has been run on real work and written down.
