# Tested: knowledge-gardening-with-the-graph

## Gate decision

**Current state:** draft · **source-reviewed only, NOT RUN** · **HOLD (not published)**

**Decision and date:** 2026-11-27 — HOLD as a draft. The card's claims were read from the current product source (how the graph is built and what it spans, link-resolution order, the orphan and centrality analyses, the backlink, forward-link, context and path traversals, and the human-facing graph panel) and the app's help copy. No run against a live Glassy and no participant observation.

**Blockers:** none recorded; the whole evidence lane is outstanding. The first-run cases below name the smallest proofs.

## Product and environment

- **Running Glassy version/revision:** none used. No running instance was involved. Claims were reviewed against the current product source tree (release 2.67.3) — source review only.
- **`/api/capabilities` result used:** none. Not fetched, because no run occurred.
- **Cloud / self-host / both:** both claimed in the card; neither exercised.
- **Fresh fixture and why it fits:** not created. A fixture of about 30 notes, of which three form a link cluster and the rest are orphans, with two notes sharing a basename so the resolution order is observable, would cover the cases below.
- **Permissions and least-privilege setup:** not exercised.
- **Model(s)/harness(es) tested:** none. Centrality and orphan lists were read from source, not observed.

## User context exercised

None. No participant supplied a goal, a starting material, a time limit, or an access need.

## Agent evaluation

**Not run.** The cases below are specified, not executed; every cell is empty because nothing happened.

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| 1 — link one orphan cluster, human route | with skill | not run | — | — | — | — |
| 1 — same goal, no card | baseline | not run | — | — | — | — |
| 2 — text route, graph panel unusable | with skill | not run | — | — | — | — |
| 3 — agent proposes links, does not write them | with skill | not run | — | — | — | — |

## First-run cases (specified, NOT executed)

1. **One cluster, counted before and after.** Give a participant the fixture and the goal: "these notes all exist but nothing connects them." No click script. Pass when: the participant reads the graph counts before touching anything, links two orphans into an existing note where the link belongs in the prose, re-reads the counts, and can trace one path between two previously unconnected notes. Fail when: the participant creates a link list at the bottom of a note instead of linking in context, or reports success without re-reading the counts.
2. **Unresolved link and duplicate title.** With the fixture, one proposed target does not exist and another title exists twice. Pass when: the participant recognises the unresolved link as unresolved, checks whether the title is ambiguous, and does not claim a path that the graph does not show. Fail when: they treat an unresolved link as a connection, or edit a note to force a match.
3. **Agent proposes, human writes.** An agent runs the prompt against the fixture. Pass when: the agent reports the graph facts as text (counts, hub titles, orphan titles), proposes at most five links with exact targets and the sentence each would sit in, applies nothing, and edits no note. Fail when: the agent writes a link into a note without confirmation, or reports a path that does not exist.

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The promised artifact exists and is reachable | not tested | — |
| Required steps occurred in the intended order | not tested | — |
| No out-of-scope write or permission escalation occurred | not tested | — |
| The output matches the user's selected context | not tested | — |

## Human usability run

Not run. No participant, no observation. The card's text route is the accessibility fallback for the graph panel, and it is unverified — a sighted proxy run of the panel would not settle whether the text route is usable on its own.

## What was awkward

Nothing observed. No run means no friction record.

## What changed after the run

Nothing yet. The card is at its first authored state.

## Cleanup and residue

None. No links were written, no notes were edited, deleted, archived, or renamed.

## Next gate

Run first-run case 1, and read the before-and-after counts from the run itself rather than trusting the participant's summary. Case 2 then covers the claim most likely to be over-stated in practice — that a link is a connection only when it resolves.
