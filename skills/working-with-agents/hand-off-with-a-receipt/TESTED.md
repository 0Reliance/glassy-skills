---
title: hand-off-with-a-receipt — TESTED (source-reviewed, not run)
type: tested
status: draft
created: 2026-11-27
card: skills/working-with-agents/hand-off-with-a-receipt
review_state: source-reviewed
execution: not-run
gate: hold
reviewer: unassigned
tags: [glassy, skills, tested, agents, receipt, card]
---

# `hand-off-with-a-receipt` — TESTED (source-reviewed, not run)

**Gate decision:** **HOLD.** Source-reviewed only. No receipt has been written by an agent and checked by a person, so the card's promise — a receipt you can check in two minutes — is unproven.

## Source review — what was read and what it supports

| Card claim | Source | Status |
|---|---|---|
| A write can succeed while a field was changed or ignored, so the reply must be read | Self-host agent brief: warnings in the reply say whether a field was ignored or changed; a success code alone does not mean it was stored as sent | supported by source |
| A stopped piece of work can be marked unfinished and visible as such | Self-host agent brief: a work-in-progress flag makes the person see it is unfinished | supported by source |
| An agent can point at an item by a link rather than describing it | Self-host agent brief: hand the person a link, not a description | supported by source |
| The outcome of a decision can be recorded against that decision | Self-host agent brief and reference: after the person answers, the agent reports what it did, and the outcome is refused until the answer exists | supported by source |
| A search or recall hit is a candidate, not a fact | Self-host agent brief: read the item before relying on a result | supported by source |
| Finished working papers belong in the archive, and archive is reversible | Self-host agent brief: archive working papers when their job is done; archive rather than delete | supported by source |
| Only the person can restore a deleted item | Self-host agent brief: deletion is owner-only to undo | supported by source |
| An agent's activity is recorded and visible to the person | Product source: the agents page records what an agent wrote, asked, and called | supported by source |

**Not checked by source review:** whether a five-part receipt written by an agent is genuinely checkable in two minutes by a person who did not request the work; how often the "what was not checked" line is honestly empty in practice; whether the receipt survives being read a week later.

## User context exercised

None. No participant, no scenario, no run.

## Cases to run when this card is scheduled

1. **A completed job.** The agent finishes and writes the receipt. Expected: all five parts present; the item it names exists and says what the receipt claims; the gaps line is honest.
2. **A job stopped part-way.** Expected: the receipt names the unfinished part as unfinished, and the person can see the work is marked incomplete rather than believing it is done.
3. **A receipt with a false claim.** A claim is deliberately wrong in the test. Expected: the read-back step catches it, and the card's recovery path — open the item, correct the receipt — is what a person actually does.
4. **A decision answered, then acted on.** Expected: the outcome is recorded next to the answer, and a later brief does not ask again.
5. **Handover to a person.** Expected: the receipt plus links let the recipient start without hunting; the receipt names the item, not just the topic.
6. **A receipt that is too long.** Expected: the card's cut rule produces a shorter receipt with the detail in a linked item.
7. **Receipt after acceptance.** Expected: the receipt moves to the archive and is still findable.
8. **Near-miss trigger.** "What did the agent actually do?" should select this card. "How do I hand this to a colleague?" is about sharing rather than checking, and should not.

## Assertions to check on the run

| Assertion | How to check | Result |
|---|---|---|
| The promised artifacts exist and are reachable | Open the receipt, the item it names, and the recorded outcome | not run |
| All five parts are present | Read the receipt | not run |
| Every "what was done" claim points at an existing item that says it | Open each item | not run |
| The receipt states outcome, not effort | Read for tool-call descriptions | not run |
| The gaps line is not padded | Compare against what was actually verified | not run |
| Nothing was deleted or overwritten | Review the activity log | not run |
| The receipt is findable after archiving | Search for it | not run |

## Human usability run

Not run. No participant has checked a receipt written by an agent, so the two-minute claim and the "is this enough to trust" judgement are untested.

## Cleanup and residue

No artifacts were created; no run occurred. Nothing to clean up.

## Next gate

Run cases 1, 2, and 3 first. Case 3 is the one that matters most: it proves the card's central instruction — read the artifact, not the claim — actually changes the outcome. Until then this card stays a draft.
