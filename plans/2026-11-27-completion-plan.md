# Glassy Skills & Workflows — completion plan

**Goal:** finish a complete local, reviewable library from the real Glassy capability/work inventory: workflows, universal helpers, integrations, context kits, agent instructions, generated catalogs, and honest evidence states.

**Architecture:** one dual-audience source per workflow; helpers remain reusable building blocks rather than fake skills; integrations are documented by direction, environment, prerequisites, and source-backed status; kits compose cards without duplicating them. Generated catalogs come from card metadata.

**Boundary:** local only. No public repository, external writes, product changes, or claims that source-verified drafts have passed human/agent execution.

## Work packages

1. Preserve the two formally reviewed cards; author the other 37 cards from the approved capability map.
2. Build a source-backed integration catalog covering agent access, dispatch, capture, Obsidian, AI, calendar, sync, media, import/export, notifications, webhooks, and operator-only integrations.
3. Build universal helpers for capability preflight, context selection, artifact read-back, decisions, evidence, memory, corrections, accessibility, provenance, freshness, cleanup, and safe action.
4. Build context/persona kits that compose the workflows without creating parallel card copies.
5. Generate `INDEX.md`, `catalog.json`, and `llms.txt`; add navigation and contributor instructions.
6. Run static validation, unit tests, JSON/link/catalog consistency checks, duplicate detection, internal-token scans, and independent spec/quality review.
7. Commit locally and file the vault/wiki record. Public creation and publication remain Eric's explicit decision.

## Acceptance criteria

- All **39** mapped workflows have complete card directories and required evidence records.
- Every agent-assisted card has an executable `prompt.md`.
- Every card has a default route, meaningful variants, prerequisites, artifacts, recovery, and an explicit not-run evidence record.
- Integration entries identify direction, cloud/self-host support, prerequisites, and source; no unsupported service claims.
- Universal helpers are reusable procedures with inputs, outputs, and a check.
- Kits route different users to composed workflows without fixed identity stereotypes.
- Generated catalogs reconcile exactly with on-disk cards and contain no unpublished-as-tested claims.
- Validator and unit tests pass; catalog counts, links, JSON, and duplicate checks pass.
- Independent spec and quality findings are resolved or recorded as blockers.
- No public/external action is presented as done.

## Completion record — 2026-11-28

All collection and static acceptance criteria are complete. The final maintainer review and verification evidence are in `reviews/2026-11-28-completion-review.md`. Two final independent reviewers failed before reading the repository because of provider quota; this is recorded rather than represented as approval. All 39 workflows remain draft, and public release remains outside this package's scope.

## Public surface v0.2 — 2026-11-28

Added a premium user-facing repository surface: branded README, outcome-based routing, starter guide, workflow chooser, workflow anatomy, safe agent hand-off, evidence guide, real examples, FAQ, glossary, three owned board images with provenance, and a public-surface validator. The surface passes its link, voice, product-truth, alt-text, media-hash, and preview-boundary checks. Public repository creation, a release license, and publication remain owner decisions.
