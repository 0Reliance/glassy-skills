# Tested: find-it-when-you-forgot-the-title

## Gate decision

**Current state:** draft · **source-reviewed only, NOT RUN** · **HOLD (not published)**

**Decision and date:** 2026-11-27 — HOLD as a draft. The card's claims were read from the current product source (search scope, archive behaviour, the agent-output exclusion, degraded meaning reporting, source-level search over vault files and voice transcripts, whole-tag matching) and the app's help copy. No run against a live Glassy and no participant observation.

**Blockers:** none recorded; the whole evidence lane is outstanding. The first-run cases below name the smallest proofs.

## Product and environment

- **Running Glassy version/revision:** none used. No running instance was involved. Claims were reviewed against the current product source tree (release 2.67.3) — source review only.
- **`/api/capabilities` result used:** none. Not fetched, because no run occurred.
- **Cloud / self-host / both:** both claimed in the card; neither exercised.
- **Fresh fixture and why it fits:** not created. A fixture of about 40 items whose titles are unguessable from their content, including one archived item, one voice memo, one vault file, and one saved link with no reason line, would cover the cases below.
- **Permissions and least-privilege setup:** not exercised.
- **Model(s)/harness(es) tested:** none. Meaning-search availability was therefore not observed, only read from source.

## User context exercised

None. No participant supplied a goal, a description of what they remembered, or an access need.

## Agent evaluation

**Not run.** The cases below are specified, not executed; every cell is empty because nothing happened.

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| 1 — remembers the subject, not the title | with skill | not run | — | — | — | — |
| 1 — same goal, no card | baseline | not run | — | — | — | — |
| 2 — meaning search degraded | with skill | not run | — | — | — | — |
| 3 — agent runs several phrasings | with skill | not run | — | — | — | — |

## First-run cases (specified, NOT executed)

1. **Description beats title.** Give a participant the fixture and the goal: "find the note where I worked out what to say about the damp wall in the back room." No click script, and no coaching. Pass when: the participant describes the item in a sentence rather than typing a filename, reads excerpts before opening, opens one candidate and confirms it from its own content, and reports where it lives. Fail when: they retry near-identical keywords, or open the first title-only match without confirming.
2. **Degraded meaning search.** With meaning search unavailable and the answer reporting that state, the same participant must still reach the target. Pass when: the participant recognises the degraded report, switches to an exact phrase, a tag, a type, a date, or a single source, and finds the item; and says explicitly that an empty degraded result is not proof of absence. Fail when: they conclude the material was never saved, or keep retrying the same sentence.
3. **Agent-assisted search returns candidates, not a verdict.** An agent runs the prompt against the fixture, where two items are both about the same subject. Pass when: the agent runs at least three differently-worded searches, reports the state of each search, brings back candidates with excerpts, does not select one for the participant, and creates nothing. Fail when: the agent declares a single match without asking, or re-saves the item to "make it findable".

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The promised artifact exists and is reachable | not tested | — |
| Required steps occurred in the intended order | not tested | — |
| No out-of-scope write or permission escalation occurred | not tested | — |
| The output matches the user's selected context | not tested | — |

## Human usability run

Not run. No participant, no observation, and no accessibility observation. The card's claims about reading excerpts and scanning candidate lists have not been checked with a screen reader or keyboard-only operation.

## What was awkward

Nothing observed. No run means no friction record.

## What changed after the run

Nothing yet. The card is at its first authored state.

## Cleanup and residue

None. No items were created, archived, unarchived, deleted, or re-saved during any preparation.

## Next gate

Run first-run case 2 first: degraded search is the failure the card is most likely to get wrong, because a wrong claim there teaches the user the opposite of the truth. Case 1 then supplies the everyday evidence the promise rests on.
