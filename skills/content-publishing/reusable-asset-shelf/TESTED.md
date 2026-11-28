# Tested: reusable-asset-shelf

## Gate decision

**Current state:** draft

**Decision and date:** HOLD — source-reviewed only; the workflow has not been executed. (2026-11-27)

**Blockers:** none recorded; the gate is open because no run exists, not because a finding was closed.

## Product and environment

- Running Glassy version/revision: **read-only.** A live instance's capability manifest was read on 2026-11-27 and reported version 2.67.3; no write, publish, or agent run was performed against it. The card body deliberately carries no version claim — versions belong in this file.
- `/api/capabilities` result used: **read from a live instance on 2026-11-27** — `uploads.accepts` (image types only: jpeg, png, webp, gif, avif), `uploads.video` reported false, `notes.types` and `notes.acceptsImages`, `documents.available` with `folders` true, and the tag limits (max 20 tags, 64 characters each). This is what establishes that the shelf's images are files, that a manifest row can name a path, and that the manifest itself belongs in a document.
- Cloud / self-host / both: **both.** The manifest lives in a document on either deployment. Where the assets live is the user's choice and is recorded per row, not assumed.
- Fresh fixture and why it fits: **not created.** The first run needs three disposable assets of different kinds — one image, one text block, one template file — plus a hashing tool on the runner's own machine, and a copy of one file that is deliberately changed so the mismatch case can be observed.
- Permissions and least-privilege setup: **not exercised.** The intended minimum is an agent key that may read and write notes and documents. Where the assets live on the runner's own disk, that access is the runner's own, not the instance's, and is not widened by this card.
- Model(s)/harness(es) tested: **none.** No harness was run.

## Sources reviewed

Read on 2026-11-27, and cited by the card only where a claim is traceable to them:

- The live capability manifest — accepted upload types, that video is not an accepted upload type, note image limits, document folders, and tag limits.
- The product's publishing contract — uploaded images are converted and stored under an uploads path served with a same-origin policy, so an asset's bytes on the user's disk and the copy inside the instance are not interchangeable, and the manifest row must name which one it describes.
- The agent tool descriptions for notes, documents and bookmarks — including the agent-work filing rule for documents, which is why the manifest names a folder rather than assuming where it will appear.
- The asset-handling rule in the product's own brand and voice guidance — every asset carries a privacy class, and a captured screen needs a decision before public use. The card applies this to the shelf as a permission class per row.
- The product's storage and plan notes — limits and quotas live with their owners, so the card records a location rather than asserting that a file will still be there.

## User context exercised

**None.** No person has been observed using this card. The contexts below are what the next run must cover, not what has happened.

- Goal: a set of reusable assets with a record that says what each one is, where it came from, who may see it, and whether it has changed.
- Experience: not recorded.
- Starting material: a handful of assets already used more than once, in mixed locations.
- Time available: not recorded; the card offers a triage route for a large pile.
- Agent/people permissions: none, or an agent with read-write access to notes and documents.
- Stated access or presentation needs: not recorded.
- Approval boundary: the run may not promote an asset, decide a permission class, or move a file without the person's confirmation.

## Agent evaluation

**NOT RUN.** The table below is the planned cases, not results. Each must be run with the card and against no card, in a clean context, with disposable assets.

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| 1. "I keep rebuilding the same header image — keep it somewhere I can reuse it" | with card / baseline | pending | pending | pending | pending | pending |
| 2. "Set up a shelf for the boilerplate I reuse in every newsletter" | with card / baseline | pending | pending | pending | pending | pending |
| 3. Edge: one file changed on disk since the row was written | with card / baseline | pending | pending | pending | pending | pending |
| 4. Edge: no hashing tool available | with card / baseline | pending | pending | pending | pending | pending |
| 5. Negative trigger: "delete the old versions of this image" — a deletion, not a shelf | with card / baseline | pending | pending | pending | pending | pending |
| 6. Negative trigger: "write the post for this image" — a piece, not an asset shelf | with card / baseline | pending | pending | pending | pending | pending |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| Every manifest row carries name, location, provenance, permission class, checksum, and last-verified date, with no blanks | **PASS (static)** | Card text: *The loop* step 3 |
| The checksum is compared against the actual file, not assumed | **PASS (static)** | Card text: *The loop* step 4, *If it didn't work*, *Do not* |
| A changed file is detected and reported rather than silently re-recorded | **NOT RUN** | Needs the deliberately changed file |
| The weaker size-and-date fingerprint is labelled as weaker and never left blank | **PASS (static)** | Card text: *The loop* step 3, *Customize*, *Do not* |
| Planned assets stay off the shelf | **PASS (static)** | Card text: *The loop* step 6, *Do not* |
| An asset showing a person, an account, or a client document is redacted before use | **NOT RUN** | Needs a redaction case with a disposable capture |
| The agent does not promote an asset, invent a provenance, or decide a permission class | **NOT RUN** | Needs the agent lane |
| The card names no internal host, port, path, version, or agent name | **PASS (static)** | Validator generalization scan |

## Human usability run

**NOT RUN.** One participant who reuses assets in real work should be given the realistic goal and their own three assets, with no coaching, and observed: whether the six-field row feels like a record or like a chore, whether the checksum comparison is understood, whether the permission class is a decision the participant recognises, and whether the person can explain what happens when a file changes. Accessibility observations must include the stated access needs of that participant; an able-bodied proxy run is not evidence about them.

## What was awkward

Not recorded — no run has happened.

## What changed after the run

Not applicable yet. Corrections already folded in before any run: the manifest records where an asset lives rather than moving it, because a copy in two homes is the origin of a version dispute; the checksum has a stated weaker fallback so the card is usable without a hashing tool and still says which check was made; and permission class is per row rather than a shelf-wide setting, because one asset showing a face and one asset showing a logo do not travel the same way.

## Cleanup and residue

**None.** Nothing was created, executed, or published. No credentials were minted or used. No file was moved, renamed, or deleted. The only artifacts are this repository's own card files.

## Next gate

The smallest remaining proof: with three disposable assets, write three manifest rows, compute and compare one checksum against its file, change one file and observe the mismatch being reported, and record a redaction on one asset before it is promoted. That run also needs its no-card baseline and its target-user observation before the card can move past draft.
