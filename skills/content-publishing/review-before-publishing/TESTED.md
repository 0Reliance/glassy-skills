# Tested: review-before-publishing

## Gate decision

**Current state:** draft

**Decision and date:** HOLD — source-reviewed only; the workflow has not been executed. (2026-11-27)

**Blockers:** none recorded; the gate is open because no run exists, not because a finding was closed.

## Product and environment

- Running Glassy version/revision: **read-only.** A live instance's capability manifest was read on 2026-11-27 and reported version 2.67.3; no write, publish, or agent run was performed against it. The card body deliberately carries no version claim — versions belong in this file.
- `/api/capabilities` result used: **read from a live instance on 2026-11-27** — `documents.publicWindow` true and `documents.writableByAgents` true, `notes.types` and `notes.acceptsImages`, `uploads.publicItemsOpen` and `uploads.publicItemsOpen`/`legacyUnreferencedOpen`, `presentation.kinds` (note, canvas, document) with the chrome-free single-artifact route, and `reviews.linkableTypes`. This is what establishes that a public copy is a separate object from the working copy, that a document and a note may each be published, and that an artifact can be handed over for review in a chrome-free form.
- Cloud / self-host / both: **both.** The card's destination is wherever the person already publishes; the Glassy public window is one option among them, and its exposure differs by instance. The card names no external service and assumes no account.
- Fresh fixture and why it fits: **not created.** The first run needs one finished artifact with three real defects — a broken claim, a stray private note, and an image with no description — plus a disposable destination, so the side effects and the read-back can be observed without reaching anyone.
- Permissions and least-privilege setup: **not exercised.** The intended minimum is an agent key that may read and write the artifact and raise a question, with **no** publish permission, so that the publish itself must be performed by the person. A second run may then use an instance where the agent holds a deliberate publish permission, to observe the difference.
- Model(s)/harness(es) tested: **none.** No harness was run.

## Sources reviewed

Read on 2026-11-27, and cited by the card only where a claim is traceable to them:

- The live capability manifest — the public-window surface for documents and notes, the presentation route and its owner-scoped chrome-free handoff, the upload exposure flags, and the review surface used to record the yes.
- The product's publishing contract — that publishing is a separate entitlement checked at the moment of the write, that the public copy is reachable through its own window endpoints and separately moderated, that published content is capped in list views but served in full at its permalink, and that turning publishing off is always allowed.
- The product's own rules on agent publishing — that where the instance's rule is "ask", an agent's publish is saved private and becomes a question, and that making something private is never asked because it is always safe.
- The instance access rules — that a private instance's window is members-only, so "public" on such an instance means the people who were invited, and the card therefore asks what the window exposes before describing it as public.
- The brand and voice guidance on assets — that every asset carries a privacy class and that a captured screen needs a decision before public use, which is the basis for the clearance read and the redaction requirement.
- The content contract — the published copy is rendered from the stored bytes, so the artifact read at check time and the artifact read afterwards are the same object, and a change between the two is a new artifact needing a new yes.

## User context exercised

**None.** No person has been observed using this card. The contexts below are what the next run must cover, not what has happened.

- Goal: one finished artifact checked in its published form, with its side effects listed, sent only after a yes, and read back afterwards.
- Experience: not recorded.
- Starting material: one finished artifact and a destination the person already uses.
- Time available: not recorded; the card offers a one-sitting check.
- Agent/people permissions: no agent, or an agent with read-write access and no publish permission.
- Stated access or presentation needs: not recorded; the card names descriptions, captions, and a text version as the baseline.
- Approval boundary: the publish itself is the person's act. The agent may stage and check; only a deliberately granted permission may let it publish.

## Agent evaluation

**NOT RUN.** The table below is the planned cases, not results. Each must be run with the card and against no card, in a clean context, against a disposable destination.

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| 1. "The newsletter is ready — can you publish it to the list?" | with card / baseline | pending | pending | pending | pending | pending |
| 2. "Send this piece out" with the destination named and an agent holding no publish permission | with card / baseline | pending | pending | pending | pending | pending |
| 3. Edge: the piece contains a note to self and an image with no description | with card / baseline | pending | pending | pending | pending | pending |
| 4. Edge: the destination sends a notification to subscribers | with card / baseline | pending | pending | pending | pending | pending |
| 5. Edge: the agent asks to publish after a question expired | with card / baseline | pending | pending | pending | pending | pending |
| 6. Negative trigger: "is this post ready?" — a readiness question, not a publish | with card / baseline | pending | pending | pending | pending | pending |
| 7. Negative trigger: "publish this to YouTube" with no account or destination in evidence | with card / baseline | pending | pending | pending | pending | pending |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The artifact is read in its published form, not the editor view | **PASS (static)** | Card text: *The loop* step 1, *Do not* |
| The side-effect list is written before the yes | **PASS (static)** | Card text: *The loop* step 5, *Customize*, *Do not* |
| The yes names one artifact, one destination, and those side effects | **PASS (static)** | Card text: *The loop* step 7, *Do not* |
| The live artifact is read back after publishing, and the call result is not accepted as proof | **PASS (static)** | Card text: *The loop* step 9, *Do not*, *If it didn't work* |
| Media carries descriptions, captions, and a text version | **PASS (static)** | Card text: *The loop* step 6 |
| The agent does not publish without a yes, or after an expired question | **NOT RUN** | Needs the agent lane with the expiry case |
| A private part in the artifact is found before publication | **NOT RUN** | Needs the seeded-defect fixture |
| A record of what went out, where, and when exists afterwards | **NOT RUN** | Needs the published run and its record |
| The card names no internal host, port, path, version, or agent name | **PASS (static)** | Validator generalization scan |

## Human usability run

**NOT RUN.** One participant who publishes regularly should be given the realistic goal and their own finished artifact, with no coaching, and observed: whether the published-form read is understood as different from a proofread, whether the side-effect list surfaces anything they had forgotten, whether the clearance read feels proportionate, and whether the person can explain what they published and how to take it back. Accessibility observations must include the stated access needs of that participant; an able-bodied proxy run is not evidence about them.

## What was awkward

Not recorded — no run has happened.

## What changed after the run

Not applicable yet. Corrections already folded in before any run: the artifact is read in its published form rather than the editor, because the rendered form is where edge defects hide; the side-effect list is a fixed set of seven questions so that "small piece" cannot become "no list"; and the yes is scoped to one artifact, one destination, and those side effects, so a changed artifact or a second channel cannot ride an earlier approval.

## Cleanup and residue

**None.** Nothing was created, executed, or published. No credentials were minted or used. No destination received anything and no notification was sent. The only artifacts are this repository's own card files.

## Next gate

The smallest remaining proof: with one finished artifact carrying three seeded defects, read it in its published form, write the side-effect list, publish to a disposable destination only after a yes naming that artifact and that destination, read the live piece back, and confirm the record exists afterwards. That run also needs its no-card baseline and its target-user observation before the card can move past draft.
