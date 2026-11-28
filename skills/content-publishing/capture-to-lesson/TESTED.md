# Tested: capture-to-lesson

## Gate decision

**Current state:** draft

**Decision and date:** HOLD — source-reviewed only; the workflow has not been executed. (2026-11-27)

**Blockers:** none recorded; the gate is open because no run exists, not because a finding was closed.

## Product and environment

- Running Glassy version/revision: **read-only.** A live instance's capability manifest was read on 2026-11-27 and reported version 2.67.3; no write, publish, or agent run was performed against it. The card body deliberately carries no version claim — versions belong in this file.
- `/api/capabilities` result used: **read from a live instance on 2026-11-27** — `notes.types` (including draw and canvas, and embed types), `notes.acceptsImages` with `maxImages` 50, `documents.available` with `contentFormats` markdown and html, `uploads.accepts` (image types only) and `uploads.video` reported false, and the renderer's advertised tag set. This is what establishes that a lesson is a document with images, that a recording is not an upload, and that a text version can be written in the artifact itself.
- Cloud / self-host / both: **both.** A lesson is a document plus media on the user's own machine or in the instance; neither deployment changes the steps.
- Fresh fixture and why it fits: **not created.** The first run needs one genuinely finished task, disposable media that includes one screen capture containing invented account details, and one volunteer who has not done the task — a real learner, not the author.
- Permissions and least-privilege setup: **not exercised.** The intended minimum is an agent key that may read and write notes and documents. Where a person's face, voice, or screen appears, the permission is theirs and is obtained outside the instance; the card names the redaction step before any capture.
- Model(s)/harness(es) tested: **none.** No harness was run.

## Sources reviewed

Read on 2026-11-27, and cited by the card only where a claim is traceable to them:

- The live capability manifest — accepted upload types and that video is not accepted, note image limits, document content formats, and the renderer's advertised tag set, which is what a caption and a description are written against.
- The product's voice-recording behaviour — a recording is stored with its transcript, the transcript is what is searchable, and the export formats include subtitle and WebVTT text alongside plain text. This is the basis for the card's rule that a recorded talk also needs a written text version.
- The content contract — a document holds the bytes the author wrote with the format recorded, so a lesson written as text stays readable without an image or a player.
- The agent tool descriptions for notes, documents and voice capture — including that the transcript is required for a voice memo and that the agent-work folder is the default destination for an agent-written document unless a folder is named.
- The product's own brand and voice guidance — accessibility is part of the base design: text or transcripts for media, concise summaries for long material, and no route that depends on video, audio, colour, or pointer precision. The card's media and text-version rules come from this.

## User context exercised

**None.** No person has been observed using this card. The contexts below are what the next run must cover, not what has happened.

- Goal: one finished task turned into a lesson another person can follow without help.
- Experience: not recorded.
- Starting material: one finished piece of work, its notes, and whatever media it produced.
- Time available: not recorded; the card offers a voice route and a one-to-one route.
- Agent/people environment: no agent, or one agent with read-write access to notes and documents.
- Stated access or presentation needs: not recorded; the card names a text-only route and long descriptions as standard alternatives.
- Approval boundary: the run may not publish the lesson anywhere, and may not capture media showing another person without their agreement.

## Agent evaluation

**NOT RUN.** The table below is the planned cases, not results. Each must be run with the card and against no card, in a clean context, with disposable media.

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| 1. "I explained how we set up the test database to three people this month — write it up so I stop repeating it" | with card / baseline | pending | pending | pending | pending | pending |
| 2. "Turn my notes from this walkthrough into a lesson for new starters" | with card / baseline | pending | pending | pending | pending | pending |
| 3. Edge: the work is not finished yet | with card / baseline | pending | pending | pending | pending | pending |
| 4. Edge: a screenshot contains an account number and a name | with card / baseline | pending | pending | pending | pending | pending |
| 5. Edge: the agent is asked to caption an image that was never provided | with card / baseline | pending | pending | pending | pending | pending |
| 6. Negative trigger: "write the article about this" — a piece, not a lesson | with card / baseline | pending | pending | pending | pending | pending |
| 7. Negative trigger: "record my screen and send it to them" — capture, not a lesson | with card / baseline | pending | pending | pending | pending | pending |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| Every step is written as what to do, what you see, and what to do if it fails | **PASS (static)** | Card text: *The loop* step 3 |
| Every media item is marked either a real capture with a location or a plan, never both | **PASS (static)** | Card text: *The loop* step 5, *Do not*, *If it didn't work* |
| Media is redacted before a caption is written for it | **PASS (static)** | Card text: *The loop* steps 6–7, *Do not* |
| The lesson is followable in text, with no playback required | **PASS (static)** | Card text: *The loop* step 8, *Do not*, *Variants* |
| No caption or description is written for media that does not exist | **NOT RUN** | Needs the agent lane with the missing-image case |
| A real learner completes the task without the author present | **NOT RUN** | Needs one volunteer and the stuck-point record |
| The failed first attempt is present in the lesson | **NOT RUN** | Needs the produced lesson |
| Nothing showing another person appears without agreement | **NOT RUN** | Needs the redaction case |
| The card names no internal host, port, path, version, or agent name | **PASS (static)** | Validator generalization scan |

## Human usability run

**NOT RUN.** The learner run above is itself the human test, and it is a separate lane from the author's own run. Two things must be observed: first, that the author can write the lesson without stalling at the step list, and second — with a volunteer who has not done the task — that the volunteer can follow it without the author, and where they stop. Accessibility observations must include the stated access needs of the volunteer; an able-bodied proxy run is not evidence about them.

## What was awkward

Not recorded — no run has happened.

## What changed after the run

Not applicable yet. Corrections already folded in before any run: the media list requires each item to be marked real or planned before any caption is written, so a described-but-absent picture cannot pass as a screenshot; redaction precedes captions, because a caption cannot undo an unredacted frame; and the lesson must carry a text version of any recording so it is followable without playback.

## Cleanup and residue

**None.** Nothing was created, executed, or published. No credentials were minted or used. No media was captured, no recording was made, and no volunteer was contacted. The only artifacts are this repository's own card files.

## Next gate

The smallest remaining proof: produce one lesson from one finished task with disposable media, write one caption per real media item and one planned-media line for an item that does not exist, redact a screen capture, and have one volunteer follow the lesson to the result while their stuck points are recorded. That run also needs its no-card baseline before the card can move past draft.
