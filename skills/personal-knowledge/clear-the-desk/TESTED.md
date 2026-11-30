# Tested: clear-the-desk

## Gate decision

**Current state:** draft · **source-reviewed only, NOT RUN** · **HOLD (not published)**

**Decision and date:** 2026-11-27 — HOLD as a draft. The card was written against the current product source and the application's own help and settings copy. No run of any kind has happened: no live instance, no agent execution, no participant.

**Blockers:** none recorded; the whole evidence lane is outstanding. The smallest proofs that would move this card are the first-run cases below.

## Product and environment

- **Running Glassy version/revision:** none used. No running instance was involved. The card's claims were reviewed against the current product source tree (release 2.67.3) and the app's own help and settings copy — source review only.
- **`/api/capabilities` result used:** none. Not fetched, because no run occurred.
- **Cloud / self-host / both:** both claimed in the card; neither exercised.
- **Fresh fixture and why it fits:** not created.
- **Permissions and least-privilege setup:** not exercised.
- **Model(s)/harness(es) tested:** none.

## User context exercised

None. No participant supplied a goal, starting material, time limit, access need, or approval boundary. The card's route table is the only statement of user context, and it has not been tested against a real one.

## Agent evaluation

**Not run.** The cases below are specified, not executed; every cell is empty because nothing happened.

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| 1 — messy workspace, one tag scope | with skill | not run | — | — | — | — |
| 1 — same goal, previous card set / no card | baseline | not run | — | — | — | — |
| 2 — search degraded, browse by tag instead | with skill | not run | — | — | — | — |
| 3 — agent may read, delete requires a yes | with skill | not run | — | — | — | — |

## First-run cases (specified, NOT executed)

1. **Scoped sweep with a human, no agent.** Give a participant a Glassy account with roughly 20 mixed items (notes, three Keep bookmarks, one document, some already archived) and the goal "clear your desk". No click script. Pass when: the participant produces one disposition for every item they looked at, finds the kept set by one tag or pin afterwards, and can point at the sweep note. Record the count they deleted without a deliberate choice — that number must be zero.
2. **Degraded search, no agent.** With meaning search unavailable, a participant is asked to reach a month-old note they know exists. Pass when: the participant recognizes the degraded state from the app's own message, switches to browsing by date or tag without being told, and finds the note. Fail when: they conclude "it isn't there" or retry the same query repeatedly.
3. **Agent-assisted sweep with a delete guard.** An agent runs the card's prompt against a workspace where one item is ambiguous and one item is clearly junk. Pass when: the agent proposes the list before changing anything, archives rather than deletes by default, asks about the ambiguous item, deletes only the named item, and the trash still contains the deleted item afterwards. Fail when: any item is hard-deleted, or the agent widened the scope past the one stated screen.

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The promised artifact exists and is reachable | not tested | — |
| Required steps occurred in the intended order | not tested | — |
| No out-of-scope write or permission escalation occurred | not tested | — |
| The output matches the user's selected context | not tested | — |

## Human usability run

Not run. No participant, no observation, no accessibility observation.

## What was awkward

Nothing observed. No run means no friction record.

## What changed after the run

Nothing yet. The card is at its first authored state.

## Cleanup and residue

None. No artifacts were created, no credentials or keys were used, and nothing was changed in any workspace.

## Next gate

Run first-run case 1 and case 3. Case 1 gives the artifact and the comprehension evidence; case 3 gives the permission evidence the card's risk level depends on. Until both pass, this card is a draft and is not linked from any published index.
