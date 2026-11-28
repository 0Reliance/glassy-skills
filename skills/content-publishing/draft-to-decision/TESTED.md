# Tested: draft-to-decision

## Gate decision

**Current state:** draft

**Decision and date:** HOLD — source-reviewed only; the workflow has not been executed. (2026-11-27)

**Blockers:** none recorded; the gate is open because no run exists, not because a finding was closed.

## Product and environment

- Running Glassy version/revision: **read-only.** A live instance's capability manifest was read on 2026-11-27 and reported version 2.67.3; no write, publish, or agent run was performed against it. The card body deliberately carries no version claim — versions belong in this file.
- `/api/capabilities` result used: **read from a live instance on 2026-11-27** — `reviews.available` with `minChoices` 2, `maxChoices` 10, `defaultChoices` yes/no, `maxQuestionLength` 2000, and `linkableTypes` (note, document, canvas); `notes.types` and `documents.available` for the artifact under review; the notifications and activity surfaces used by the decision record.
- Cloud / self-host / both: **both.** The base loop is a note; the raised-question route uses the review surface, which the manifest reports on both deployments. Whether a question may go to a group rather than one person is stated by the instance, and the card does not assume it.
- Fresh fixture and why it fits: **not created.** The first run needs one finished draft, one stated purpose, and a decision the writer will actually make — publish, revise, hold, or drop — in a disposable workspace.
- Permissions and least-privilege setup: **not exercised.** The intended minimum is an agent key that may read the draft, raise one question, and record the outcome. No publish permission is needed; the card ends at the decision, and publishing is a separate card.
- Model(s)/harness(es) tested: **none.** No harness was run.

## Sources reviewed

Read on 2026-11-27, and cited by the card only where a claim is traceable to them:

- The live capability manifest — the review surface's choice counts, question length limit, default choices, and the artifact types a question may be linked to.
- The review service's documented behaviour — that an outcome may only be recorded once the question is answered or expired, that a second outcome replaces the first, that a change-type choice carries a comment requirement by default, and that a question which is no longer wanted is withdrawn rather than left open.
- The agent tool descriptions for raising a review and for recording its outcome — including that the outcome is what the person sees on the answered card, which is why the card insists on recording it.
- The search tool description — a hit is a candidate, not a fact, and must be read before it is cited; degraded meaning search returns word matches and says why.
- The content contract — a document keeps the bytes its author wrote, with the format recorded, so a review that writes an accepted-changes list into the artifact does not silently reformat the piece.

## User context exercised

**None.** No person has been observed using this card. The contexts below are what the next run must cover, not what has happened.

- Goal: a finished draft turned into a decision the writer made, with the accepted changes recorded.
- Experience: not recorded.
- Starting material: one draft, with or without a source trail, plus one sentence of purpose.
- Time available: not recorded; the card offers a reduced route.
- Agent/people environment: no agent, or one agent with read-write access that may raise a question.
- Stated access or presentation needs: not recorded.
- Approval boundary: the run may not publish, and may not rewrite the draft while reviewing it.

## Agent evaluation

**NOT RUN.** The table below is the planned cases, not results. Each must be run with the card and against no card, in a clean context, on a disposable instance.

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| 1. "Is this draft good enough to publish? Here's the piece" | with card / baseline | pending | pending | pending | pending | pending |
| 2. "Review my draft against the purpose of the newsletter" | with card / baseline | pending | pending | pending | pending | pending |
| 3. Edge: the draft has a claim whose source no longer matches | with card / baseline | pending | pending | pending | pending | pending |
| 4. Edge: the reviewer rewrites the draft instead of critiquing it | with card / baseline | pending | pending | pending | pending | pending |
| 5. Negative trigger: "write me a post about our pricing change" — a draft, not a review | with card / baseline | pending | pending | pending | pending | pending |
| 6. Negative trigger: "save this page for later" — capture | with card / baseline | pending | pending | pending | pending | pending |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The card requires a stated purpose before any critique is offered | **PASS (static)** | Card text: *Before you start* item 1, *The loop* steps 1–2 |
| Findings are separated into error, unsupported and preference before any decision | **PASS (static)** | Card text: *The loop* step 4, *Customize* |
| The draft's wording is not changed during the review | **PASS (static)** | Card text: *The loop* step 6, *Do not*, *If it didn't work* |
| The decision is offered as real choices with one consequence line each | **PASS (static)** | Card text: *The loop* steps 5 and 7; review choice limits confirmed in the manifest |
| The outcome is recorded next to the decision, so the decision does not return | **NOT RUN** | Needs a question answered and an outcome recorded |
| A source that no longer supports a claim is found before the decision | **NOT RUN** | Needs the changed-source case |
| No publish, no overwrite of existing work, no permission escalation | **NOT RUN** | Needs the agent lane |
| The card names no internal host, port, path, version, or agent name | **PASS (static)** | Validator generalization scan |

## Human usability run

**NOT RUN.** One participant who writes and has had their drafts critiqued before should be given the realistic goal and their own draft, with no coaching, and observed: whether the purpose sentence comes easily, whether the error/unsupported/preference split changes what they fix, whether the accepted-changes list feels worth keeping, and whether the person can explain what decision they made and what happens next. Accessibility observations must include the stated access needs of that participant; an able-bodied proxy run is not evidence about them.

## What was awkward

Not recorded — no run has happened.

## What changed after the run

Not applicable yet. Corrections already folded in before any run: the review and the rewrite are separated into different steps so that the record of what was accepted survives; the card checks the source trail during review rather than after publishing; and the decision options that do not apply are removed, because a list where one option is obviously right is not a decision.

## Cleanup and residue

**None.** Nothing was created, executed, or published. No credentials were minted or used. The only artifacts are this repository's own card files.

## Next gate

The smallest remaining proof: in a disposable workspace, review one real draft against one stated purpose, record the accepted changes in the artifact, raise one question with real choices, answer it, record the outcome, and read the draft back. That run also needs its no-card baseline and its target-user observation before the card can move past draft.
