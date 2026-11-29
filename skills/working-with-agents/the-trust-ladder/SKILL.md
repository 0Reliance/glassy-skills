---
name: the-trust-ladder
description: Give an agent the least access it needs and no more, then widen it one rung at a time when the work proves it. Use when deciding what an agent may read, write, ask, or publish, or when you want to lower an agent's access without losing its memory.
compatibility: Glassy cloud or self-host. Needs a named agent key. Publishing and letting an agent publish without asking are plan-dependent; check the instance's capability manifest before promising either.
metadata:
  status: draft
  family: working-with-agents
  works_with: cloud,self-host
  requires: agent
  capabilities: agent-keys,notes,documents,decisions,publish
  time_minutes: "20"
  risk: medium
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# The trust ladder

**Promise** — "My agent can do exactly what its job needs, and I can tell which rung it is standing on."

**For** — You are about to connect an agent and cannot answer "what should it be allowed to do?", or an agent already runs and you want to review its reach. If the agent has no name yet, start with give-your-agent-a-desk. If the question is how a decision reaches you, use run-a-decision-queue. If it is what an agent should do when left alone, use house-rules-for-an-agent.

**Works with** — our cloud, your machine, or your own server. A named agent key is the unit of access. Every rung below is visible in the agent's key list. **Publishing differs by plan and by instance** — read your manifest before you promise a publishing rung. Cheapest base path: read-only, which is a real rung, not a placeholder.

**Where in Glassy** — Agent keys settings · Agents page · Decisions · the capability manifest

## The four rungs

| Rung | What the agent may do | What it may not do | Where you set it |
|---|---|---|---|
| 1 — Read | Search, read, recall, list | Write anything; ask you anything | Key scope: read-only |
| 2 — Write | Create and update its own notes and documents | Publish; act for other people | Key scope: read and write |
| 3 — Ask | Everything in rung 2, plus raise a question in Decisions with choices and their consequences | Decide for you; publish | Same key; the asking is the agent's own act |
| 4 — Publish | Everything in rung 3, plus make something public without a question | Reach other people's space | Per-key publish setting, where your plan and instance offer it |

**Rungs 1 to 3 are yours to set on any instance. Rung 4 depends on the plan.** Where an agent would otherwise ask before publishing, a paid plan can let you give one key the standing trust to publish on its own. Where the instance publishes directly, there is no question to remove — read the manifest before you promise anyone a rung.

**Default:** the lowest rung that lets the job finish. Rung 1 for research, rung 2 for writing, rung 3 for anything where it must choose between real alternatives, rung 4 only for an agent whose publishing you have already watched once.

## Choose your way

| If this is true now | Use this path |
|---|---|
| You have not connected the agent yet | Start at rung 1 and set the key read-only |
| The agent's job is finished | Lower the rung or revoke the key; its memory stays until the key is gone |
| The agent asks you too much | It is on rung 3 and using it; narrow what you let it ask, not its access |
| The agent keeps hitting a limit | Read the manifest: plan limits and the number of keys are facts, not failures |
| Several agents work for you | Give each its own rung and its own key; do not share one key |
| You want it to act for other people | That is reach on a self-hosted instance, a separate grant from the key's scope |

**Default:** the base loop. Ask only for missing information that changes which path is safe.

## Before you start

1. A named agent key for this agent, and a one-line description of the job it does.
2. The capability manifest for your instance and plan — it states whether named keys are available, how many keys you may hold, and whether a publishing rung exists at all.
3. One real task, so you can test the rung rather than imagine it.

## The loop

1. **Write the job in one sentence.** "Summarises my week" or "answers questions about my notes." A job you cannot write down cannot have a rung. *Artifact: one sentence.*
2. **Pick the lowest rung that can finish it.** Use the table above. **Decision point:** if the sentence contains "and also," you have two jobs and probably two rungs — or one rung and one agent. *Artifact: one chosen rung.*
3. **Set the key to that rung's scope.** Read-only is a real choice and it is reversible; widening is also reversible. *Artifact: one key at the chosen scope.*
4. **Give the agent a written boundary** it can act on: what to do without asking, what to ask about, what never to touch. One short note, in the agent's own space or a shared note, whichever the job needs. *Artifact: one boundary note.*
5. **Run the real task once.** Watch for the failure this rung is supposed to prevent. *Artifact: one completed task under the rung.*
6. **Check the boundary held.** Look at the agent's activity: what it wrote, what it asked, what it did not do. *Artifact: one activity check.*
7. **Widen one rung only if the task failed for lack of access** — not because the agent asked nicely. Write down why, so the next rung has a reason attached. *Artifact: one written reason, if you widened.*

## You end with

One sentence naming the job · one key at a chosen rung · one boundary note · one completed task · one activity check · one written reason for any widening.

## Customize

- **The rung** — default is the lowest that finishes the job.
- **What it may ask about** — default: publishing, deleting or overwriting the person's work, spending money, anything leaving Glassy, and real choices between alternatives.
- **How long the key lives** — keys can be given an end date or left open. Default: an end date for a project agent, open for a permanent one.
- **How much it can see** — default: its own space plus the shared workspace; another person's private notes are never in scope.
- **Your review rhythm** — default: check the agent's activity when its job changes, not every day.
- **How the ladder is shown to you** — default: a short table you can read aloud. One rung per line, in plain words. If you would rather have fewer rungs, collapse them to "reads" and "writes", and keep the boundary note for everything else.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

The agent's job is one sentence, its key sits at the rung that job needs, its boundary is written where it can read it, and you can point to one task that ran inside that boundary.

## Variants

- **A research agent** — rung 1. It reads and summarises; every word it produces is yours to keep.
- **A publishing agent** — rung 4, on an instance and plan that offers it. Give it one narrow thing to publish, and watch the first one.
- **Several agents, one job each** — one key and one rung per job; a shared key makes the work unreadable.
- **Lowering without losing memory** — narrowing the scope keeps the agent's own space; revoking the key ends it. Choose which one you actually want.
- **Fewer rungs** — reads and writes are enough to start. The ask rung and the publish rung are additions you make when a real job needs them, not steps you must complete.

## If it didn't work

- **What the user sees:** the agent is refused a write, or asks about something trivial, or the key list is full.
- **What to do:** read the manifest rather than guessing. A refusal names the limit; the key limit names how many you may hold and turning one off frees a place. If the agent asks about trivia, tighten the boundary note, not the scope — asking is cheap and access is not.
- **You widened and it still failed.** Go back one rung and write down what actually blocked it. Two widenings in a row usually means the job was never one job.

## Do not

- Start an agent on rung 4 because it is convenient.
- Give several agents one key.
- Widen access because an agent asked for it.
- Treat the number of keys you can hold as a target.
- Grant reach to other people's space as a shortcut around a scope change.

## Agent prompt

If an agent performs any step of this card, use [prompt.md](prompt.md). It must state the rung it is operating at, refuse anything above it, and never widen its own access.

## Evidence

See [TESTED.md](TESTED.md). Source-reviewed against the current product documentation and a live instance's capability manifest; no run has been performed. This card stays a draft until the rungs are exercised on a real instance.
