---
name: house-rules-for-an-agent
description: Write down the rules an agent works by — where it files things, what it asks about, what it never does alone — so it stops needing you for small things. Use when an agent keeps asking the same questions, files work in the wrong place, or you want its standing instructions written once instead of repeated.
compatibility: Glassy cloud or self-host. The rules can be a plain note you write yourself; an agent only needs to be able to read notes and search.
metadata:
  status: draft
  family: working-with-agents
  works_with: cloud,self-host
  requires: agent
  capabilities: notes,search,recall,agent-keys
  time_minutes: "25"
  risk: low
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# House rules for an agent

**Promise** — "My agent knows the standing rules, so I only get asked about things that are actually mine to decide."

**For** — You keep answering the same questions — "where should this go?", "should I publish it?" — or your agent files work in a place you have to tidy afterwards. If the agent has no name yet, start with give-your-agent-a-desk. If the open question is how much it may reach, use the-trust-ladder. If it is how it should ask, use run-a-decision-queue.

**Works with** — our cloud, your machine, or your own server. The rules can be one note you write by hand; nothing here needs an agent to be useful. An agent that can read notes and search is enough to follow them. Cheapest base path: one note, five lines.

**Where in Glassy** — Notes · Search · the agent's own space · Decisions

## Choose your way

| If this is true now | Use this path |
|---|---|
| You want the rules written down once | Base loop below |
| Your agent already over-asks | Write the ask-list first; that is usually the whole fix |
| Your agent files everything in one place | Write the filing rules before the rest |
| Your agent works on more than one kind of job | One rules note per job, all from the same template |
| Several people share this Glassy | One shared rules note; each agent reads it |
| You would rather say it than write it | Say each rule out loud to the agent once, then write it down |

**Default:** the base loop. Ask only for missing information that changes which path is safe.

## Before you start

1. Three real moments the agent got something wrong or asked about. Your corrections are the raw material.
2. One note to hold the rules.
3. A decision about where the rules live, made below.

## The loop

1. **Collect the corrections.** Write down each thing the agent asked or did that you would rather it stopped doing. Three is enough to start. *Artifact: a list of corrections in your own words.*
2. **Name the three places, because they are not interchangeable.** Your working space holds what you are working on. The archive holds finished work, still findable. The agent's own space holds what only the agent needs — its working notes, its memories, its run state — kept out of your lists, and still visible to you so you can move anything out. *Artifact: three named places.*
3. **Write the rules as short lines.** One rule per line, in the form "Do X" or "Ask me before Y". Keep the whole note under a page. *Artifact: one rules note.*
4. **Write the four standard rules.** Where finished work goes (the archive, not your working space). That a working note meant only for the agent stays in its own space. That the agent asks before publishing, deleting or overwriting your work, spending money, sending anything outside Glassy, or making a change to shared state. And that anything the agent writes for you carries a title you can scan and a reason you can find later. *Artifact: four rules in the note.*
5. **Decide where the rules live.** **Decision point:** in your shared space, so you can edit them and the agent can find them, or in the agent's own space, so they sit beside that agent's working material while remaining visible to you. Default: shared, because rules you cannot see are rules you cannot keep. If the rules are specific to one job, keep a copy in that agent's own space instead. *Artifact: one rules note in a chosen place.*
6. **Hand the rules over and check they landed.** Have the agent read the note back to you and say what it will do when the rules and a request disagree. *Artifact: one read-back.*
7. **Run one real task.** Watch for the correction you wrote the rule for. *Artifact: one task that followed the rules.*
8. **Change one rule at a time.** When something goes wrong again, edit the rule that was missing rather than adding a second one. *Artifact: one edited rule.*

## You end with

One list of corrections in your own words · one rules note under a page, with the four standard rules included · one read-back from the agent · one task that followed the rules · one rule you edited afterwards.

## Customize

- **The length** — default one page. Rules nobody re-read are decoration.
- **The tone** — default plain and literal. "Ask me before publishing" beats a paragraph about caution.
- **Which rules are hard** — default: publishing, deleting or overwriting your work, spending, anything leaving Glassy, and shared or admin state. Everything else is a preference the agent may bend.
- **Where they live** — default: your shared space, with a copy in the agent's own space when the rules are specific to one job.
- **Who else reads them** — default: you and the agent. People rules are a separate note so you can share them without sharing the rest.
- **How they read** — default: short lines, one rule each, no tables and no colour to carry meaning. An agent that has to scroll back to check a rule will not check it.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

One note holds the rules, the agent read them back correctly, and a real task came out the way the rules described — including the filing rule and one ask it made instead of guessing.

## Variants

- **One agent, several jobs** — a shared note for the standing rules, plus one short note per job for what is different about that job.
- **Several people share the Glassy** — one shared rules note that says who may see what; keep private notes out of it.
- **An agent you rarely watch** — the rules note is your only handle on it. Keep it in the shared space and read it when you change the agent's job.
- **Voice-first** — say the rules out loud once, then have the agent write them into the note and read them back.

## If it didn't work

- **What the user sees:** the agent keeps asking about the same thing, or files work in the wrong place again.
- **What to do:** the rule is probably too vague to act on. "Be more organised" cannot be followed; "a finished plan goes to the archive, a working note stays in the agent's own space" can. Rewrite that one line and run the task again. If the agent says it cannot find the rules note, the note may not be where the agent looks — check that it is in the shared space and that the agent has read access.
- **The agent read the rules and disagreed.** Ask it which rule it thinks conflicts and why. A rule that always loses to the agent's judgement is not a rule; either sharpen it or drop it.

## Do not

- Write a manual. Rules that take ten minutes to read will not be applied.
- Add a second rule when the first one was not specific enough.
- Put every preference in the hard-rules list, or nothing will ever feel hard.
- Assume the agent knows the rules because you have told it once in a chat.
- Keep the only copy of the rules where the agent cannot see it.

## Agent prompt

If an agent performs any step of this card, use [prompt.md](prompt.md). It must read the rules back, follow them exactly, and ask when a rule does not cover the case in front of it.

## Evidence

See [TESTED.md](TESTED.md). Source-reviewed against the current product documentation and a live instance's capability manifest; no run has been performed. This card stays a draft until the rules note is written and followed in a real task.
