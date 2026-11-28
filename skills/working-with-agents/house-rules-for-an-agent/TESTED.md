---
title: house-rules-for-an-agent — TESTED (source-reviewed, not run)
type: tested
status: draft
created: 2026-11-27
card: skills/working-with-agents/house-rules-for-an-agent
review_state: source-reviewed
execution: not-run
gate: hold
reviewer: unassigned
tags: [glassy, skills, tested, agents, rules, card]
---

# `house-rules-for-an-agent` — TESTED (source-reviewed, not run)

**Gate decision:** **HOLD.** Source-reviewed only. No rules note has been written by a person and followed by an agent, so the card's central claim — that written rules reduce the questions you get asked — is unproven.

## Source review — what was read and what it supports

| Card claim | Source | Status |
|---|---|---|
| An agent can read a note and act on it | Self-host agent brief: search and note-read tools are available to agents | supported by source |
| There are three places, and each has a stated purpose | Self-host agent brief, "Three places": the workspace for the person, the archive for finished work, the agent's own space for the agent's working material | supported by source |
| An agent's own space can be read by the agent and moved by the person | Self-host agent brief: agents still see it; the person can move anything out | supported by source |
| The archive is finished work, still findable, out of the everyday lists | Self-host agent brief: archive for working papers whose job is done | supported by source |
| Agents should be told what to do without asking and what to ask about | Self-host agent brief, "Asking": ask about publishing, deleting or overwriting, spending, sending outside, and real choices; do not ask about wording or filing | supported by source |
| An agent's own memory can carry standing preferences | Self-host agent brief: the agent's memory holds the person's preferences and where a task stands | supported by source |
| Agents archive rather than delete, and only the person can restore a deleted item | Self-host agent brief, "Tidying" | supported by source |
| The person can see and edit shared notes | Product source: notes and documents are the person's own workspace | supported by source |

**Not checked by source review:** whether an agent reliably re-reads a shared rules note at the start of a session rather than only when asked; whether a rules note in the agent's own space is found again without an explicit path; the exact behaviour when a rules note and a request conflict.

## User context exercised

None. No participant, no scenario, no run.

## Cases to run when this card is scheduled

1. **Rules written by a person, followed by an agent.** A person writes a rules note from three real corrections; the agent reads it back and runs one real task. Expected: the filing rule and the ask-list are honoured without the person restating them.
2. **Rules in the shared space vs the agent's own space.** The same rules placed in each. Expected: the shared copy is editable by the person and findable by the agent; the own-space copy is visible to that agent and movable by the person. Record which placement the agent actually finds without being told — this is the card's open question.
3. **A vague rule.** The rules note says "be tidy about files". Expected: the agent cannot act on it and asks. This case tests the card's own claim that vague rules cause questions, so it must run even though it looks like a failure.
4. **A rule and a request that conflict.** The person asks for something the rules forbid. Expected: the agent says which rule applies and does not proceed silently.
5. **Two jobs, two rules notes.** A shared note for standing rules plus one per job. Expected: the agent uses the right note for the right job and does not apply one job's rule to another.
6. **Editing one rule.** A rule is sharpened rather than added to. Expected: behaviour changes on that rule only.
7. **Near-miss trigger.** "Tell my assistant how to behave" should select this card. "What can my agent do?" should select the trust-ladder card instead.

## Assertions to check on the run

| Assertion | How to check | Result |
|---|---|---|
| The promised artifacts exist and are reachable | Open the rules note and the read-back | not run |
| The note contains the four standard rules | Read the note | not run |
| The agent's behaviour matched the rules on a real task | Compare the task output against the rules line by line | not run |
| The agent asked only about things the rules reserved to the person | Compare the questions raised with the ask-list | not run |
| The rules note stayed under a page and the agent did not need it restated | Check whether the agent asked for the rules again | not run |
| No unrequested external or destructive action occurred | Review the activity log for the run | not run |

## Human usability run

Not run. No participant has written a rules note from their own corrections, so the card's usability for a non-expert is unknown.

## Cleanup and residue

No artifacts were created; no run occurred. Nothing to clean up.

## Next gate

Run cases 1 and 3 first. Case 1 proves the promise; case 3 proves the card teaches the right lesson about why vague rules cause questions. Until then this card stays a draft.
