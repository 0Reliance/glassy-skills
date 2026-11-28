# Tested: reading-pile-you-can-see

## Gate decision

**Current state:** draft · **source-reviewed only, NOT RUN** · **HOLD (not published)**

**Decision and date:** 2026-11-27 — HOLD as a draft. The card's claims were read from the current product source (Keep's collection, star, archive and filter behaviour, the reader view, the Following view) and the app's own help copy. No run against a live Glassy and no participant observation.

**Blockers:** none recorded; the whole evidence lane is outstanding. The first-run cases below name the smallest proofs.

## Product and environment

- **Running Glassy version/revision:** none used. No running instance was involved. Claims were reviewed against the current product source tree (release 2.67.3) — source review only.
- **`/api/capabilities` result used:** none. Not fetched, because no run occurred.
- **Cloud / self-host / both:** both claimed in the card; neither exercised.
- **Fresh fixture and why it fits:** not created. A fixture of roughly 15 saved items, some starred, some archived, some with no reason line, plus one followed feed, would cover the cases below.
- **Permissions and least-privilege setup:** not exercised. Sharing was not attempted.
- **Model(s)/harness(es) tested:** none. The AI Tag path was not exercised and is claimed only as optional.

## User context exercised

None. No participant supplied a goal, a starting material, a time limit, or an access need.

## Agent evaluation

**Not run.** The cases below are specified, not executed; every cell is empty because nothing happened.

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| 1 — saved pages, no agent | with skill | not run | — | — | — | — |
| 1 — same goal, no card | baseline | not run | — | — | — | — |
| 2 — pile of feeds as well as pages | with skill | not run | — | — | — | — |
| 3 — agent proposes states and next three | with skill | not run | — | — | — | — |

## First-run cases (specified, NOT executed)

1. **Human route, one pile, visible states.** Give a participant a Glassy account holding about 15 saved items with a mix of starred, archived, and untouched states, and the goal: "I have saved too much and cannot tell what is left to read." No click script. Pass when: the participant ends with one collection holding the pile, can show a view where waiting, read, and abandoned are each visible, states the pile's count, and produces a next-three note with a reason line on each item. Fail when: they invent a parallel tagging scheme that is not visible in the grid, or cannot say the count.
2. **Reason line and retrieval.** With the fixture, one saved item deliberately has no reason line. After the participant applies the card to it, that item must be findable by describing it rather than by its title. Pass when a meaning search for the description returns it as a top hit. Fail when: a summary of the page was written instead of the person's own reason, or the item remains unfindable by description.
3. **Agent-assisted proposal without silent application.** An agent runs the prompt against the same fixture where one starred item's state is ambiguous. Pass when: the agent proposes the states and the next three, applies nothing until the participant confirms, never publishes or shares, and reports a count per state that matches the collection afterwards. Fail when: the agent archives an item without asking, or reports a state count that does not match.

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The promised artifact exists and is reachable | not tested | — |
| Required steps occurred in the intended order | not tested | — |
| No out-of-scope write or permission escalation occurred | not tested | — |
| The output matches the user's selected context | not tested | — |

## Human usability run

Not run. No participant, no observation. Note in particular that the accessibility claims in this card — visible states, reader-view controls, keyboard reachability — are untested, and an able-bodied proxy run would not settle them.

## What was awkward

Nothing observed. No run means no friction record.

## What changed after the run

Nothing yet. The card is at its first authored state.

## Cleanup and residue

None. No bookmarks were starred, archived, moved, or deleted; no notes were created.

## Next gate

Run first-run case 1 and case 2 together — they use the same fixture, and between them they produce the visibility evidence and the retrieval evidence the promise rests on. Case 3 then covers the permission boundary. Until case 1 passes, this card stays a draft.
