# Public surface design review — Glassy Skills & Workflows

**Date:** 2026-11-28<br>
**Scope:** user-facing repository surface, local only<br>
**Decision:** public-surface design complete; publication remains a separate owner decision

## Design intent

The repository should feel like a way to get something done, not a documentation dump.

The front door therefore does five jobs in order:

1. Says what the library is in one sentence.
2. Shows a real result before explaining the structure.
3. Routes by a current need, not a permanent user type.
4. Gives a safe first workflow and a complete guide.
5. Makes evidence status and approval boundaries visible.

## Delivered surface

| Surface | Purpose |
|---|---|
| `README.md` | Branded front door, outcome routing, starter paths, media proof, trust boundary |
| `START-HERE.md` | Compact context router for the current task |
| `INDEX.md` | Generated 39-workflow preview catalog |
| `docs/` | Start guide, chooser, anatomy, agent guide, evidence, examples, FAQ, glossary |
| `assets/` | Owned wordmark, three real board examples, provenance, and processing records |
| `LICENSE` | Preview rights boundary; release license still needs an owner decision |
| `CONTRIBUTING.md` | Contribution, media privacy, verification, and review rules |

## Media choices

Three real project-owned board captures were selected:

- **Sunday plan** — weekly planning, immediately legible.
- **Solo founder command** — project state, backlog, decisions, and countdown.
- **A course from your notes** — learning and reuse of an existing archive.

The internal capture footer and unused lower board margin were removed. Images were resized to 1600×500 and saved as WebP at 24–28 KB each. Source path, source checksum, output checksum, dimensions, processing, provenance, and intended use are recorded in `assets/MANIFEST.json`.

A visual pass confirmed the derivatives contain no account chip, email address, credential, personal name, or internal host data. This is a visual screening, not the owner’s final publication approval.

## Voice and product truth

The copy was written against the Glassy voice canon:

- friend-first, calm, concrete, and free of hype;
- no forbidden marketing words or urgency theater;
- hosted and self-hosted capability boundaries stated without claiming they are identical;
- Obsidian described as a complement, never a replacement;
- preview/draft status visible rather than hidden;
- no invented testimonials, counts, or proof.

## Automated gate

Added `scripts/check_public_surface.py` and six tests. It checks:

- required public pages;
- internal-token and forbidden-voice scans;
- product-truth phrases;
- Markdown and HTML links;
- image existence and alt text;
- media manifest provenance and hashes;
- maximum display-asset weight;
- preview honesty and current workflow count.

The public-surface check is part of `scripts/check_repo.py`, so it runs in the whole-repository gate.

## Verification

- Public-surface check: **PASS**
- Unit tests: **32 / 32**
- Workflow cards: **39 / 39**
- Helpers: **14 / 14**
- Integrations: **31 / 31**
- Whole-repo checks: **PASS / 0 failures**
- Media: **3 showcase images + 1 wordmark**, all hashed and under 300 KB

## Remaining publication gates

1. Owner review of the public voice, examples, and rights boundary.
2. A release license decision; the current file is intentionally all-rights-reserved preview only.
3. A final visual review of the rendered GitHub README on light and dark themes.
4. Public repository creation and remote publication, which require explicit owner approval.
5. A real human read-through to verify that a stranger can choose a first workflow without help.

No public repository, external service, or product code was changed.
