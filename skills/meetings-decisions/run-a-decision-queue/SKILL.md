---
name: run-a-decision-queue
description: Run the decisions waiting on you as one queue — each with real choices and what each choice leads to — so you answer them once instead of piecemeal. Use when decisions pile up, when you have several agents asking, or when a question arrives without a clear alternative.
compatibility: Glassy cloud or self-host. Needs an agent that can raise questions; a queue can also be run by hand in a note. How many questions can wait at once, and how many an hour, is plan-dependent and stated in the instance's capability manifest.
metadata:
  status: draft
  family: meetings-decisions
  works_with: cloud,self-host
  requires: agent
  capabilities: decisions,notes,calendar,search,activity
  time_minutes: "20"
  risk: low
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# Run a decision queue

**Promise** — "Every decision waiting on me is in one place, each with the choices and what each choice actually leads to — and I answer them once."

**For** — Decisions arrive one at a time from different agents, or they sit unanswered, or a question reaches you with options you cannot tell apart. If an agent has no name yet, start with give-your-agent-a-desk. If the open question is what an agent may do, use the-trust-ladder. If you want a summary of what changed, use daily-agent-brief.

**Works with** — our cloud, your machine, or your own server. A question reaches you as a card under Decisions with the item it is about beside it. How many questions can wait at once, and how many can be asked in an hour, depend on your plan — the manifest states them, and a refusal names the number. On a self-hosted instance with several people, a question can go to a group with a rule for when it counts as decided. Cheapest base path: one note listing your open decisions, each with two choices and their consequences.

**Where in Glassy** — Decisions · Notes · Calendar · agent activity · Search

## What a good decision looks like

| Part | Without it | With it |
|---|---|---|
| The question | "What should I do?" | One sentence with a subject you can act on |
| The choices | One option, or two options that mean the same thing | Two to ten distinct options, all of them real |
| The consequence of each | You guess | One line per choice saying what it leads to |
| The item | You hunt for it | The note, document or board it is about, opened beside the question |
| The deadline | It waits forever | A time by which the answer is needed, if there is one |
| The outcome | The answer and the result are two separate facts | The decision and what was done because of it, together |

**Default:** a question with two real choices, one line of consequence for each, and no deadline unless the work really has one.

## Choose your way

| If this is true now | Use this path |
|---|---|
| Several agents are asking you things | Base loop below — the queue is the point |
| One question came in with unclear options | Fix the options first; see the recovery section |
| You decide with other people | Group route, on a self-hosted instance where the group exists |
| The same question recurs weekly | A scheduled check-in rather than a queue |
| No agent is connected | Keep the same four parts in one note you maintain |
| You want fewer decisions, not faster ones | Fix the agent's access instead; see the-trust-ladder |

**Default:** the base loop. Ask only for missing information that changes which path is safe.

## Before you start

1. One place you will look to see what is waiting. Default: the Decisions view.
2. The list of open decisions, however you gathered them.
3. A rule for what counts as a real decision. Default: if there is only one sensible answer, it is a task, not a decision.

## The loop

1. **Gather everything waiting.** Open decisions, plus anything a note or your calendar says is pending a choice. One list. *Artifact: one list of open decisions.*
2. **For each one, write the question in one sentence,** with a subject you can act on — not "the thing". *Artifact: one sentence per decision.*
3. **Give each decision two to ten distinct choices.** If two choices lead to the same place, they are one choice. If there is only one sensible option, it is a task: take it off the queue and do it. *Artifact: real choices per decision.*
4. **Write one line per choice saying what it leads to.** "€670 on your card today", "€0 now and a two-week delay", "no payment, the offer lapses". If you cannot write the consequence, you have not decided what the options are yet. *Artifact: one consequence line per choice.*
5. **Attach the item and set a deadline where there is one.** The decision is about a specific note, document or board, and the person should see it beside the question. A deadline is a real time, not an hour from now. *Artifact: linked items and deadlines.*
6. **Send the queue.** On a self-hosted instance, a question can go to a group or a person with a rule for when it counts as decided — first answer, everyone, most of them, or one named person. *Artifact: the queue as sent.*
7. **You → answer.** Your answer is recorded with the question, so the decision and its outcome live together. *Artifact: your answers.*
8. **Agent → record the outcome.** Say what was done because of each answer, so the next queue does not ask again. *Artifact: one recorded outcome per decision.*
9. **Close the queue.** Anything nobody will answer is withdrawn, not left open. An unanswered question is still a question someone sees. *Artifact: one closed queue.*

## You end with

One list of open decisions · one question per decision, in a sentence · two to ten real choices each · one consequence line per choice · the item each decision is about, linked · deadlines where they are real · your answers, recorded · one recorded outcome per decision · one closed queue with nothing left open.

## Customize

- **The queue's home** — default: the Decisions view. A note you keep is the fallback when there is no agent.
- **How many choices** — default: two. More only when the options are genuinely different.
- **How much consequence** — default: one line each. Long enough that the difference is real.
- **Deadlines** — default: only where the work has one. A deadline on everything is a deadline on nothing.
- **Who decides** — default: you. Group rules only where a group exists and can actually decide.
- **The rhythm** — default: one pass through the queue a day. Questions are not urgent because they were asked.
- **How the queue reaches you** — default: one decision at a time, in plain words, with the item open beside it. A list you can read aloud, and a version you can answer in a single step, both work; the promise does not change.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

Every open decision has a one-sentence question, real choices, a consequence line for each, and a link to the item it is about — and every answer you gave has a recorded outcome, so nothing comes back for a second time.

## Variants

- **A group decision** — on a self-hosted instance with people, ask the group with a rule: first answer, everyone, most, or one named person. Only if that group can actually decide, and only if the agent has been given reach; without reach the group calls are refused rather than quietly ignored.
- **A weekly recurring question** — on a self-hosted instance with people, a scheduled check-in gathers a group's answers on a board instead of a queue. Better than a question that is never really asked. Where no group exists, keep it in the queue.
- **An agent that asks too much** — the queue is too long because the agent is on too high a rung. Lower the rung before you answer more.
- **A meeting's decisions** — capture them as items with choices and consequences, so the meeting ends with a queue rather than a memory.
- **Fewer decisions** — if you would rather have three real choices than ten nominal ones, say so and let the agent merge the rest. A shorter queue with honest choices beats a long one.

## If it didn't work

- **What the user sees:** a question with one option, or two options that read the same, or no idea what each answer commits you to.
- **What to do:** the question is not ready. Send it back with what it needs: distinct choices, and one line each saying what it leads to. If a choice cannot be given a consequence line, it is not a choice — remove it. If only one choice survives, it is a task, and the agent should be doing it rather than asking you.
- **The queue grows faster than you answer.** The agent is deciding to ask rather than act. Lower its rung, or narrow its rules, before you start clearing the backlog. Answering faster does not fix the cause.
- **A question expired before you answered.** It carried a deadline that passed. The fallback ran; check what it did, and re-ask only if it still stands.

## Do not

- Accept a question with one option.
- Offer options that differ in wording only.
- Ask without saying what each choice leads to.
- Set a deadline to force a decision you have not thought about.
- Leave answered questions open; record what was done.
- Ask a group to decide when no one in it can.

## Agent prompt

If an agent performs any step of this card, use [prompt.md](prompt.md). It must send real choices with consequences, respect the queue limits, and record outcomes so questions do not come back.

## Evidence

See [TESTED.md](TESTED.md). Source-reviewed against the current product documentation and a live instance's capability manifest; no run has been performed. This card stays a draft until a queue is raised, answered, and closed with recorded outcomes.
