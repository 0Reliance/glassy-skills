---
name: remember-what-matters
description: Decide what is worth keeping in Glassy and what is only a log — write durable preferences and rules into a note you own, keep session history in dated digests, and give an agent a small set of memories that survive the end of a conversation. Use when you want an agent to work the way you want it to, when you keep re-explaining yourself, or when your notes have become a log of days instead of a record of what you decided.
compatibility: Glassy cloud or self-host; no agent or AI is needed for the base loop. Notes and Documents hold what you own; agent memory and end-of-session digests are agent-assisted routes. Agent memory follows the named-agent capability; recurring People check-ins require self-host.
metadata:
  status: draft
  family: personal-knowledge
  works_with: cloud,self-host
  requires: none
  capabilities: notes,documents,memory,digest,search,tags
  time_minutes: "20"
  risk: low
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# Remember what matters

## Promise

What you decided to keep is written down in a form that will still be true next month, what merely happened is filed as history, and an agent working with you starts from your stated preferences instead of your last three messages.

## For

You keep re-explaining how you want things done. You want an agent to know your working preferences, your house rules, the projects that matter — and you do not want your library to become a diary of days that all look the same.

If you simply want to save a thought or a link, use **capture-without-sorting**. If you want to find something you wrote months ago, use **find-it-when-you-forgot-the-title**.

## Works with

Cloud or self-host. **No agent and no AI is needed** for the base loop: a durable note and a dated log note are enough on their own. The agent routes are optional and add two things — a small set of memories that survive a conversation, and a dated session record.

## Where in Glassy

Notes · Documents · Agent memory · Session digests · Tags · Search · Archive

## Choose your way

| If this is true now | Use this path |
|---|---|
| You want to do it yourself | Base loop: a durable note plus a dated log |
| An agent may read and write | Add the agent routes: a small set of memories, and a digest per session |
| You want the agent to check in with you on a schedule | Recurring check-in route (self-host, with reach) |
| Your preferences are shared with others | Put the shared ones in a shared document, not in one person's space |
| You are on a shared Glassy | Keep each person's own preferences in their own space |

**Default:** the base loop. Ask only for the fact that changes the route: whether an agent is part of this at all, and whether anything here is shared with other people.

## Before you start

1. **Make the distinction, once.** A **durable** item is a rule, a preference, or a decision that will still be true next month — how you want work done, what you always do, what you decided about a project. A **log** is a dated event: what happened on a day, what a session produced, what you read. Logs are useful; they are just not instructions. Default: write it down as durable only if you would be surprised to find it gone.
2. **Name where durable things live.** One note, titled "How I work" (or "House rules", or whatever you would say). Default: one note, kept at the top of your notes, tagged `rules`.
3. **Name where logs live.** Dated notes, or an agent's session digests. Default: dated notes tagged `log`, plus a digest per agent session.

## The loop

1. **Write the durable note.** Make one text note with the title you chose. Under it, one rule or preference per line, each in your own words, each saying what to do rather than what happened: "Drafts go in a document, not a note", "Never send an email before I read it", "Ask before archiving anything". Keep it to what you would be annoyed to have to repeat. *Artifact: one durable note with a title and a list of rules.*
2. **Give it a home so it is findable.** Tag it `rules` and pin it. A durable note you have to remember to look at will not be looked at. *Artifact: a tagged, pinned durable note.*
3. **Write one log note for today.** A note titled with today's date, holding what happened: what you worked on, what you decided, what you read, what is still open. One line per item. *Artifact: a dated log note.*
4. **Separate the two on sight.** When you write something, ask: would this still be true and still be an instruction next month? If yes, it goes in the durable note. If it is a record of an event, it goes in the log. When you are unsure, put it in the log — a rule you are not sure about should not be obeyed automatically. *Artifact: every item placed in one of the two, deliberately.*
5. **If an agent works with you, give it a small set of memories.** Store the preferences and rules that shape how it should work with you — a handful of short memories, each stating the rule and the reason. Keep memories small and specific: one rule per memory. Do not put history, project status, or anything time-bound in a memory. *Artifact: a handful of agent memories, each one rule and its reason.*
6. **Check what the agent will actually use.** Recall the memories back before you rely on them. A memory that cannot be recalled is not carrying anything. Indexing runs just after a memory is written, so a recall immediately afterwards works by the words rather than by meaning. *Artifact: the memories, recalled and read back.*
7. **End the session with a digest.** An agent posts a dated digest — a note, signed, saying what it did and what it means. That is the log half of the split: the session record belongs in the log, never in the rules. *Artifact: a dated digest.*
8. **Prune the durable note.** Read it once a month. Delete or rewrite any rule you no longer hold to. A durable note full of stale rules is worse than a short one, because it gets obeyed. *Artifact: a pruned durable note and a date you last pruned it.*
9. **Verify the split holds.** Search for a rule you wrote months ago. If it comes back, the durable half works. Search for a dated event from last month. If that comes back too, the log half works. *Artifact: one rule found, one log entry found.*

## You end with

One durable note — title, tag `rules`, pinned, one rule per line, with a prune date · dated log notes · a handful of agent memories, each one rule and its reason · a session digest · the last-prune date.

## Customize

- **The durable note** — title, tag, and whether it is pinned. Default: "How I work", tagged `rules`, pinned.
- **What counts as durable** — the test that decides. Default: "still true next month and still an instruction".
- **How many memories** — five to fifteen. Default: one rule per memory, and never more than fifteen.
- **Where logs go** — dated notes, digests, or both. Default: both.
- **Who sees what** — shared preferences live in a shared document; personal ones stay in your own space. Default: personal.
- **With an agent** — it drafts the rule lines and the digest; you approve both.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

A rule you wrote months ago comes back from search, a dated event from last month also comes back, and the agent's memories hold only rules with reasons — no history, no project status, nothing time-bound.

## Variants

- **An agent that works with you regularly.** Memories are what make the second session cheaper than the first. Keep them to preferences and standing rules; everything else stays in the log.
- **Recurring check-in.** On a self-hosted Glassy with reach, a check-in asks a question on a schedule and collects the answers on one board the group can read. Use it for the questions you would otherwise re-ask.
- **Shared household or team.** Rules that belong to everyone go in a shared document, with each person's own preferences kept in their own space. Never write another person's preferences into your space.
- **Reduced route (five minutes).** Write the durable note with three rules, tag it, pin it, and write one dated log line for today.
- **With an agent.** It proposes rule lines from what it noticed, asks you to confirm each, stores the confirmed ones, and posts a digest at the end.

## If it didn't work

- **The agent keeps forgetting your preferences.** The preferences may not be in memories yet, or they may be buried in one long memory instead of one rule each. Recall them and check they are there.
- **A memory was written but cannot be recalled.** Indexing runs just after the write, so search it by its exact words first. If it still does not come back, the memory is not doing any work — rewrite it.
- **The agent remembered something that has expired.** Memories should hold rules, not status. Move time-bound facts to the log, and correct the memory.
- **Your durable note has become a diary.** Rules and events got mixed. Move the dated sentences to the log; keep only what should still be obeyed.
- **The rules are being obeyed but you no longer agree with them.** Prune immediately — a stale rule gets followed. Stale rules are worse than no rules.
- **You cannot find a rule you are sure you wrote.** It may be in a shared document, in a document rather than a note, or in a log note where it does not belong. Search, then check the log note.

## Do not

- Put dated events, project status, or anything that changes weekly into an agent memory.
- Store one memory containing five rules. One rule per memory, or recall will return the first one.
- Write another person's preferences into your own space.
- Keep a rule you no longer hold to. Prune on a date, and write that date on the note.
- Let an agent write a rule into the durable note without your confirmation of the wording.
- Treat the log as instructions. A log records; it does not direct.

## Agent prompt

If an agent stores memories or writes session records, use [prompt.md](prompt.md). It must store one rule per memory, must keep history out of memories, must confirm rule wording before writing it, and must post the digest as a log.

## Evidence

See [TESTED.md](TESTED.md). This card is source-reviewed only: it has not been run on a live instance or with a participant, and it stays unpublished until the first-run cases there pass.
