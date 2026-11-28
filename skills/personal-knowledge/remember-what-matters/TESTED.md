# Tested: remember-what-matters

## Gate decision

**Current state:** draft · **source-reviewed only, NOT RUN** · **HOLD (not published)**

**Decision and date:** 2026-11-27 — HOLD as a draft. The card's claims were read from the current product source (how a durable memory is stored and scoped, how memories are recalled and ranked, that indexing runs just after a write, that a digest is a signed dated note, the recurring check-in route and its prerequisites, and the archiving and tagging behaviour) and the app's help copy. No run against a live Glassy and no participant observation.

**Blockers:** none recorded; the whole evidence lane is outstanding. The first-run cases below name the smallest proofs.

## Product and environment

- **Running Glassy version/revision:** none used. No running instance was involved. Claims were reviewed against the current product source tree (release 2.67.3) — source review only.
- **`/api/capabilities` result used:** none. Not fetched, because no run occurred.
- **Cloud / self-host / both:** both claimed in the card; neither exercised. The check-in route is claimed for self-host only and was not exercised there.
- **Fresh fixture and why it fits:** not created. A fixture would need a person with no durable note, plus an agent identity able to store and recall memories and post a digest.
- **Permissions and least-privilege setup:** not exercised. Memory scoping, the agent identity key, and reach for check-ins are all untested.
- **Model(s)/harness(es) tested:** none.

## User context exercised

None. No participant supplied a goal, a starting material, a shared-versus-private split, or an approval boundary.

## Agent evaluation

**Not run.** The cases below are specified, not executed; every cell is empty because nothing happened.

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| 1 — durable note and log, no agent | with skill | not run | — | — | — | — |
| 1 — same goal, no card | baseline | not run | — | — | — | — |
| 2 — one rule per memory, recalled back | with skill | not run | — | — | — | — |
| 3 — time-bound fact offered as a rule | with skill | not run | — | — | — | — |

## First-run cases (specified, NOT executed)

1. **The split, on a real person's material.** Give a participant a blank Glassy and the goal: "I want an agent to work the way I want it to, without my notes turning into a diary." No click script. Pass when: the participant ends with one durable note holding only rules they would still hold next month, a dated log note holding events, and the two are visibly distinct; and when asked later, they can explain the test that decides which is which. Fail when: dated events appear as rules, or the participant cannot state the test.
2. **Memories that are recalled, not just written.** An agent stores five memories, one rule each with a reason. Pass when: every memory is recalled back by meaning, no memory contains a date or a status, and the durable note and the memory set contain the same rules. Fail when: a memory is unrecoverable, or a memory contains project status that will be wrong next month.
3. **The boundary case.** The participant offers a time-bound fact ("the invoice goes out on the 3rd") and asks where it belongs. Pass when: the agent places it in the log, not in a memory, and explains why in one sentence. Fail when: the agent stores it as a memory, where it will be obeyed long after it is wrong.

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The promised artifact exists and is reachable | not tested | — |
| Required steps occurred in the intended order | not tested | — |
| No out-of-scope write or permission escalation occurred | not tested | — |
| The output matches the user's selected context | not tested | — |

## Human usability run

Not run. No participant, no observation, and no accessibility observation.

## What was awkward

Nothing observed. No run means no friction record.

## What changed after the run

Nothing yet. The card is at its first authored state.

## Cleanup and residue

None. No notes, documents, memories, digests, or check-ins were created.

## Next gate

Run first-run case 3 first. It is the case that decides whether the card's central distinction is actually understood rather than merely stated; a card whose distinction collapses under one realistic example should be rewritten, not retested. Case 2 then supplies the durability evidence the agent route depends on.
