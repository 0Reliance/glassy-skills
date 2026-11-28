# Tested: idea-to-draft

## Gate decision

**Current state:** draft

**Decision and date:** HOLD — source-reviewed only; the workflow has not been executed. (2026-11-27)

**Blockers:** none recorded; the gate is open because no run exists, not because a finding was closed.

## Product and environment

- Running Glassy version/revision: **read-only.** A live instance's capability manifest was read on 2026-11-27 and reported version 2.67.3; no write, publish, or agent run was performed against it. The card body deliberately carries no version claim — versions belong in this file.
- `/api/capabilities` result used: **read from a live instance on 2026-11-27** — `notes.types` (text, checklist, draw, embed types, canvas), `notes.contentFormats`, `notes.tags` limits (max 20 tags, 64 characters each), `documents.available` with `folders` and `writableByAgents`, `uploads.accepts` (image types only), and the review surface (`reviews.linkableTypes`: note, document, canvas). The manifest was used to confirm which artifact types and formats this workflow may name.
- Cloud / self-host / both: **both.** The loop uses only notes, documents, saved pages, voice memos and search, all of which the manifest reports on both deployments.
- Fresh fixture and why it fits: **not created.** The first run needs one real idea plus three to eight real sources — a note, a saved page, a voice memo, a document — in a disposable workspace, so that nothing from a real library is dragged into a draft.
- Permissions and least-privilege setup: **not exercised.** The intended minimum is an agent key that may read and write notes and documents, and nothing else; no publish permission is needed or wanted for this card.
- Model(s)/harness(es) tested: **none.** No harness was run.

## Sources reviewed

Read on 2026-11-27, and cited by the card only where a claim is traceable to them:

- The live capability manifest — note types and content formats, tag limits, document availability and folders, upload types, review linkable types.
- The product's own content contract — a document holds the bytes the author wrote, with the format recorded, and the reader's view is derived on demand. This is why the card asks for a document rather than a rewritten note, and why the trail is written inside the artifact.
- The agent tool descriptions for creating and updating documents, notes and bookmarks — including that agent-written documents are filed in the agent-work folder unless a folder is named, and that content is stored as authored.
- The search tool description — a hit is a candidate, not a fact, and it must be read before it is cited; degraded meaning search returns word matches and says why.
- The tag guidance — check the tags in use before adding new ones, so the draft does not invent near-duplicates.

## User context exercised

**None.** No person has been observed using this card. The contexts below are what the next run must cover, not what has happened.

- Goal: one piece that makes one point, with every factual claim traceable to material the writer opened.
- Experience: not recorded.
- Starting material: one idea plus a handful of sources across notes, saved pages, voice memos and documents.
- Time available: not recorded; the card offers a reduced route for an hour or less.
- Agent/people environment: no agent, or one agent with read-write access to notes and documents.
- Stated access or presentation needs: not recorded.
- Approval boundary: the run may not publish, share, or overwrite existing material.

## Agent evaluation

**NOT RUN.** The table below is the planned cases, not results. Each must be run with the card and against no card, in a clean context, on a disposable instance.

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| 1. "Turn these notes into a post about why we changed the pricing page" | with card / baseline | pending | pending | pending | pending | pending |
| 2. "I've got an idea for an article, help me build the first draft" | with card / baseline | pending | pending | pending | pending | pending |
| 3. Edge: sources exist but two of them contradict each other | with card / baseline | pending | pending | pending | pending | pending |
| 4. Edge: the writer wants the agent to write the whole thing | with card / baseline | pending | pending | pending | pending | pending |
| 5. Negative trigger: "review this draft and tell me what to do with it" — a decision, not a draft | with card / baseline | pending | pending | pending | pending | pending |
| 6. Negative trigger: "save this page for later" — capture, not drafting | with card / baseline | pending | pending | pending | pending | pending |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The card keeps the writer's argument with the agent, and never the reverse | **PASS (static)** | Card text: *Customize* ("Who writes the sentences"), step 6, *Do not* ("Let a machine's sentences stand in for your argument") |
| Every factual claim in the artifact points at a source that was opened | **NOT RUN** | Needs a produced draft and the opened sources |
| The source trail survives into the artifact and is still attached after the draft is saved | **NOT RUN** | Needs a read-back of the saved document |
| A cited source that does not say what the draft claims is found and reported | **NOT RUN** | Needs the contradicting-source case |
| The run cites only sources for this piece, not the whole library | **NOT RUN** | Needs the trace of gathered material |
| No publish, no overwrite of existing notes, no permission escalation | **NOT RUN** | Needs the agent lane |
| The card names no internal host, port, path, version, or agent name | **PASS (static)** | Validator generalization scan |

## Human usability run

**NOT RUN.** One participant who writes and has written the same way should be given the realistic goal and their own real sources, with no coaching, and observed: whether the intent step is understood before searching, whether the trail feels like help or like paperwork, whether the split between the writer's sentences and the agent's ordering is clear, and whether the person can explain what happened to the draft and what they still need to do. Accessibility observations must include the stated access needs of that participant; an able-bodied proxy run is not evidence about them.

## What was awkward

Not recorded — no run has happened.

## What changed after the run

Not applicable yet. Corrections already folded in before any run: the card separates the intent from the outline so that a draft cannot be assembled from the sources first; the agent's job is gathering, ordering, linking and checking, with drafting prose as a separate, explicit choice; and a degraded meaning search is named as a fallback state rather than treated as an empty result.

## Cleanup and residue

**None.** Nothing was created, executed, or published. No credentials were minted or used. The only artifacts are this repository's own card files.

## Next gate

The smallest remaining proof: in a disposable workspace, produce one draft from one real idea and three real sources, open every cited source, and confirm that the saved document still carries the trail and that the argument sentences are the writer's. That run also needs its no-card baseline and its target-user observation before the card can move past draft.
