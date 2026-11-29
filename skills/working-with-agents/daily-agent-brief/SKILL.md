---
name: daily-agent-brief
description: Start the day with one short brief from your agent — what changed, what is waiting on you, what it needs — instead of reading everything yourself. Use when you want a morning or start-of-session summary, or when you cannot tell what your agents have been doing.
compatibility: Glassy cloud or self-host. Needs at least one agent that can read your Glassy. Notifications and how many questions can wait are plan-dependent; check the instance's capability manifest.
metadata:
  status: draft
  family: working-with-agents
  works_with: cloud,self-host
  requires: agent
  capabilities: notes,search,recall,decisions,notifications,activity
  time_minutes: "10"
  risk: low
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# Daily agent brief

**Promise** — "One thing to read each morning tells me what changed, what is waiting on me, and what my agents are stuck on."

**For** — You open your Glassy and cannot tell what happened since yesterday, or your agents are working and you only find out when something is late. If the agent has no name yet, start with give-your-agent-a-desk. If the open question is what an agent may do, use the-trust-ladder. If it is how a decision should reach you, use run-a-decision-queue.

**Works with** — our cloud, your machine, or your own server. The brief can be a note your agent writes and you read, or a message the agent sends you. How many questions can wait at once, and how many notices you can receive, depend on your plan — the manifest states them, and a refusal names the limit. Cheapest base path: one note, three headings, no notification.

**Where in Glassy** — Notes · Search · Decisions · agent activity · notifications

## Choose your way

| If this is true now | Use this path |
|---|---|
| You want to read it in your own time | Base loop: the brief is a note you open when you are ready |
| You want to be told it exists | The agent also sends one short notice pointing at the note |
| You want it spoken rather than read | The agent reads the brief aloud or as text you can dictate from |
| Several agents work for you | One brief that covers all of them, with each agent named |
| You have no agent connected | The same three headings, written by hand from your recent items |
| You would rather have less | Ask for one heading only: what is waiting on me |

**Default:** the base loop. Ask only for missing information that changes which path is safe.

## Before you start

1. At least one agent that can read your Glassy and write a note.
2. A time of day when you will actually read it.
3. A rough picture of what "recent" should mean — the last day, or since your last brief.

## The loop

1. **Decide what the brief covers.** The last day, or since the last brief. Default: since your last brief, so nothing is skipped and nothing repeats. *Artifact: one stated window.*
2. **Agent → gather, do not summarise from memory.** It reads what changed recently, what is waiting for you in Decisions, and what its own space says it was in the middle of. *Artifact: one gathered set, drawn from the workspace rather than from recall alone.*
3. **Agent → write one note with three headings.** *Changed since last time* — what is new or different. *Waiting on you* — the decisions and questions only you can answer. *Stuck or blocked* — what the agent needs and why. *Artifact: one brief note with three headings.*
4. **Agent → lead with the answer.** The first line is the one thing that matters today, then the three headings. Do not open with a description of what the brief covers. *Artifact: one lead line.*
5. **Agent → optionally send one short notice** saying the brief is ready and pointing at the note. A notice is a pointer, not a copy. Default: on, but one a day, and never the brief's content. *Artifact: one notice.*
6. **You → read and act.** Open the note, answer anything under "waiting on you" in Decisions, and tell the agent what to do next. *Artifact: your answer, in the place the agent will look.*
7. **Agent → record the outcome.** When it acts on your answer, it says what it did, so the next brief can tell you that the thing is finished rather than asking again. *Artifact: one recorded outcome.*
8. **You → check the brief once a week.** Did it tell you something you did not know? If not, the brief is gathering the wrong things. *Artifact: one weekly judgement.*

## You end with

One brief note per period with three headings and a lead line · optionally one short notice pointing at it · your answer recorded where the agent looks · one recorded outcome per answered question · one weekly judgement about the brief itself.

## Customize

- **The window** — default: since your last brief.
- **The headings** — default: changed, waiting on you, stuck. One heading is enough if you want less.
- **Delivery** — default: a note you open, plus one notice a day. Notes only is fine.
- **How it reaches you** — default: text you can skim, and the same content available to read aloud.
- **The agent's job list** — default: every agent you have, each named, so you know who did what.
- **How long it is** — default: as long as it needs to be and no longer. If you want only the items that need you today, say so and keep the rest in the note for later.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

A brief note exists with a lead line and three headings, at least one item under "waiting on you" points at a real decision, and the answer you gave shows up in the next brief as an outcome rather than as an open question.

## Variants

- **Several agents** — one brief, one line per agent. Split briefs only when each agent's work is large enough to need its own.
- **A group of people** — one brief per person on a self-hosted instance, each naming its own agent and asking only what that person can answer.
- **A weekly brief instead of a daily one** — same three headings, wider window, same read-back.
- **No agent** — write the three headings yourself from your recent items and your open questions; the promise is the same.

## If it didn't work

- **What the user sees:** the brief says nothing changed when you know something did, or it repeats yesterday.
- **What to do:** the agent is likely recalling instead of reading. Ask it to gather from your recent items and your open decisions and to say which window it used; if it still cannot find something you can see, the search may be answering by words only, which the reply should say. An empty brief is honest; a confident wrong brief is not.
- **The brief is long.** Cut a heading, not the lead line. If it is still long, ask for one line per agent and nothing else.

## Do not

- Let the brief become a copy of everything that happened.
- Open with process rather than the answer.
- Send the brief's content as a notice.
- Let the brief ask you for something only another person can answer.
- Keep asking about the same item; the outcome record is what stops the repeat.

## Agent prompt

If an agent performs any step of this card, use [prompt.md](prompt.md). It must gather before it writes, lead with the answer, name its window, and record what it did with your answer.

## Evidence

See [TESTED.md](TESTED.md). Source-reviewed against the current product documentation and a live instance's capability manifest; no run has been performed. This card stays a draft until a brief is produced and read.
