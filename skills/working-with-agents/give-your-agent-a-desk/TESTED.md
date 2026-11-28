---
title: give-your-agent-a-desk — TESTED (source-reviewed, not run)
type: tested
status: draft
created: 2026-11-27
card: skills/working-with-agents/give-your-agent-a-desk
review_state: source-reviewed
execution: not-run
gate: hold
reviewer: unassigned
tags: [glassy, skills, tested, agents, card]
---

# `give-your-agent-a-desk` — TESTED (source-reviewed, not run)

**Gate decision:** **HOLD.** Source-reviewed only. No run of any kind has been performed, so no behaviour, artifact, permission, or recovery path is proven.

## Source review — what was read and what it supports

| Card claim | Source | Status |
|---|---|---|
| A named key per agent, agent name shown on what it writes | Self-host agent brief: named key required before first write; status resource shows the name as verified | supported by source |
| Agent work is attributed to the agent's name, not the person's | Self-host agent brief: authorship is recorded; an unnamed client is recorded generically | supported by source |
| Three places: workspace, archive, agent's own space | Self-host agent brief, "Three places"; own space is kept out of the person's lists and remains visible and movable by them | supported by source |
| Own space holds the agent's memories and working material | Self-host agent brief; memory tools write to the agent's own space and recall reads it | supported by source |
| A stored memory may not be searchable immediately | Self-host agent brief and reference: recall is a candidate, not a fact; a just-written memory can miss a search until it is indexed | supported by source |
| Search results are leads, not facts | Self-host agent brief: read the item before relying on a result | supported by source |
| The instance publishes a capability manifest naming its mode and lanes | Self-host agent brief: read the capability manifest once per session | supported by source; live manifest read on a self-hosted instance and confirmed `agentIdentity.mode: named-keys` with note and document write lanes |
| Two clients declaring the same name share one identity | Self-host agent brief: attribution follows the declared or pinned name | supported by source |

**Not checked by source review:** the exact wording a given instance shows for a key that is read-only, whether every client surfaces the agent's name in the author filter, and whether a stored memory is visible by identifier immediately on every deployment.

## User context exercised

None. No participant, no scenario, no run.

## Cases to run when this card is scheduled

1. **First-time setup, self-host.** Fresh workspace, one agent with a write key. Expected: the note the agent writes shows the agent's name as author; the person finds it with the search bar's author filter; the agent's own space lists the one memory.
2. **First-time setup, cloud.** Same as above on a cloud account. Expected: identical authorship behaviour. This path is where named keys, publish-asking, and question limits first appeared on cloud, so it is the path most likely to have drifted.
3. **Read-only key.** The agent is asked to write a note. Expected: the write is refused with a scope message; the agent does not fall back to writing through the person's sign-in.
4. **Recall after a restart.** The agent stores one memory, the session ends, a later session asks for it. Expected: the memory is returned. Record whether it was missing on the first search and found on a second, since that is a timing fact the card mentions.
5. **Same name, two clients.** Two clients declare the same agent name. Expected: the shared-identity behaviour described in source, and the person can tell it happened.
6. **Own-space visibility and move.** The person opens the agent's own space and moves one item into the workspace. Expected: the item appears in the person's workspace and disappears from the agent's own list.
7. **Near-miss trigger.** "Give my assistant a job" should not select this card (it is a task-assignment request, not an identity-and-space request). "Set up my agent so I can see what it writes" should.

## Assertions to check on the run

| Assertion | How to check | Result |
|---|---|---|
| The promised artifacts exist and are reachable | Open the note, the memory, and the own-space list by identifier | not run |
| The note's author is the agent, not the person | Read the author field; filter search by author | not run |
| The agent did not write through the person's sign-in | Check the item's recorded author kind | not run |
| A read-only key cannot write | Attempt one write and read the refusal | not run |
| The card's step order was followed | Agent trace: verify identity before writing | not run |
| The agent's own space stayed out of the person's lists | Search the person's workspace for the memory text | not run |

## Human usability run

Not run. No participant has attempted this card. Nothing in this record should be read as evidence that a person can select, complete, or recover from this loop.

## Cleanup and residue

No artifacts were created; no run occurred. Nothing to clean up.

## Next gate

Run cases 1, 3, and 4 first. They cover the promise (named identity, own space, recall) and the single most likely break (the write arriving under the person's name). Until then this card stays a draft and is not listed in any published index.
