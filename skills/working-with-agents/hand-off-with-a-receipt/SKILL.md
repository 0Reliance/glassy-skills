---
name: hand-off-with-a-receipt
description: Finish a job with a written receipt — what was done, what was verified, what was not, and what is still open — so the work can be checked instead of trusted. Use when an agent has been working and you need to know what it actually did, or when handing work to a person or another agent.
compatibility: Glassy cloud or self-host. Needs an agent that can write notes. A receipt can also be written by hand when no agent is connected.
metadata:
  status: draft
  family: working-with-agents
  works_with: cloud,self-host
  requires: agent
  capabilities: notes,documents,decisions,search,activity
  time_minutes: "15"
  risk: low
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# Hand off with a receipt

**Promise** — "When the work stops, I have a receipt I can check in two minutes instead of a claim I have to take on trust."

**For** — An agent has been working on something and you need to know what it actually did, or you are passing work to a person or to another agent and want the handover to be checkable. If the agent has no name yet, start with give-your-agent-a-desk. If the open question is how a question reaches you, use run-a-decision-queue. If it is how often you get a summary, use daily-agent-brief.

**Works with** — our cloud, your machine, or your own server. The receipt is one note, written by the agent or by you. Nothing extra is required beyond being able to write a note and read back what you wrote. Cheapest base path: five lines in one note.

**Where in Glassy** — Notes · Documents · Decisions · agent activity · Search

## Choose your way

| If this is true now | Use this path |
|---|---|
| The agent finished and you need to check it | Base loop below |
| Work is passing to another person | The receipt is the handover; also link the items themselves |
| Work is passing to another agent | The receipt plus what the next agent needs, and nothing else |
| The agent stopped part-way | Same receipt, with the unfinished part named as unfinished |
| A decision you made still has no result | The receipt records the outcome against that decision |
| You want no agent involved | Write the same five lines yourself at the end of your own work |

**Default:** the base loop. Ask only for missing information that changes which path is safe.

## Before you start

1. One piece of work with a beginning and an end. If nobody can say what "finished" means, the receipt will say "in progress".
2. The ability to read back what was written, not just that a write succeeded.
3. A decision of where the receipt lives: your working space, so you find it again, or the agent's own space, if the receipt is the agent's private record. Default: your working space.

## The loop

1. **Agree what "finished" means before the work starts.** One sentence. If you cannot write it, that is the first thing to fix. *Artifact: one sentence.*
2. **Agent → do the work.** *Artifact: the work itself.*
3. **Agent → write the receipt as one note, five parts.**
   - **What was done** — the outcome in one or two sentences, not a list of tool calls.
   - **Where it is** — the item, by title and link, so you can open it.
   - **What was checked** — what the agent actually verified, and how. "Read the file and confirmed the three names match" is a check. "Looked into it" is not.
   - **What was not checked** — the honest gaps, including the ones the agent was not able to reach.
   - **What is still open** — anything unfinished, waiting on someone, or needing your decision.
   *Artifact: one receipt note with five parts.*
4. **Agent → read the receipt back and check it against the work.** Every claim in "what was done" must point at something that exists and says what the receipt says it says. *Artifact: one read-back.*
5. **Agent → record the outcome of any decision you made.** When your answer caused something to happen, say what happened, so the decision and its result sit together rather than two separate facts. *Artifact: one recorded outcome.*
6. **You → check the receipt, not the agent.** Open the item it names. Look at the "what was not checked" line first — that is where the risk is. *Artifact: one checked receipt.*
7. **You → decide what happens next.** Accept it, send it back with a correction, or keep it as a working note. Accepting is a decision; record it where the agent will see it. *Artifact: one recorded decision.*
8. **Agent → file the receipt where it belongs.** A receipt for work you accepted is history; move it to the archive so it stays findable without crowding your working space. *Artifact: one filed receipt.*

## You end with

One sentence naming what finished · one receipt note with five parts · one read-back · one recorded outcome per decision you made · one recorded decision to accept, correct, or continue · one filed receipt once accepted.

## Customize

- **Length** — default: five parts, one page. A receipt that needs reading is a report, not a receipt.
- **What counts as "checked"** — default: the agent verified against a source it can point at. If it could not, that belongs under "what was not checked".
- **Voice** — default: text you can skim, and available to read aloud. The same words either way.
- **Where it lives** — default: your working space, then archived once accepted.
- **Who sees it** — default: you. Share it, or the items it names, only when work is actually passing to someone.
- **How it reads** — default: one item per line, plain words, no colour or symbols carrying the meaning. A receipt you can read aloud in a minute is a receipt you will actually check.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

A receipt exists with all five parts, you opened the item it names and it says what the receipt claims, and the gaps line is not empty just to look complete.

## Variants

- **Handing to a person** — the receipt plus links to the items; the person should not have to hunt.
- **Handing to another agent** — the receipt, what the next agent needs, and the one thing not to redo. Nothing else.
- **Stopping part-way** — same five parts; name the unfinished part as unfinished. A partial receipt is useful; a complete-looking one is not.
- **A recurring job** — one receipt per run, kept together by a tag, so you can compare this week's with last week's.

## If it didn't work

- **What the user sees:** the receipt says "done" and you cannot find the thing it refers to.
- **What to do:** the claim and the artifact are separate. Ask for the item's title and link and open it. If it does not exist, the receipt is describing work that was never written down — the fix is to write it now, or to correct the receipt. Do not accept a receipt that names nothing.
- **The receipt lists tool calls instead of results.** Ask for the outcome and the location instead; a call list is a log, and you cannot check a log against reality.
- **The gaps line is empty but you know something was missed.** Add the gap yourself and ask which part of the work it touches.

## Do not

- Accept "done" as a receipt.
- Let the receipt describe effort instead of outcome.
- Hide the gaps line to look thorough.
- File a receipt before you have checked the item it names.
- Record an outcome the agent did not verify.

## Agent prompt

If an agent performs any step of this card, use [prompt.md](prompt.md). It must write all five parts, verify each claim against the artifact, and report honestly what it did not check.

## Evidence

See [TESTED.md](TESTED.md). Source-reviewed against the current product documentation and a live instance's capability manifest; no run has been performed. This card stays a draft until a receipt is produced and checked.
