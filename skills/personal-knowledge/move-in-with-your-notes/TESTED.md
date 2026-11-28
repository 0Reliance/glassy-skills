# Tested: move-in-with-your-notes

## Gate decision

**Current state:** draft · **source-reviewed only, NOT RUN** · **HOLD (not published)**

**Decision and date:** 2026-11-27 — HOLD as a draft. The card's routes were read from the current product source (import and export endpoints, Vault Browser push/pull, the Obsidian connection and its failure states) and the application's own help copy. Nothing was executed against a running Glassy, and no participant was observed.

**Blockers:** none recorded; the whole evidence lane is outstanding. See the first-run cases below.

## Product and environment

- **Running Glassy version/revision:** none used. No running instance was involved. Claims were reviewed against the current product source tree (release 2.67.3) and the app's help copy — source review only.
- **`/api/capabilities` result used:** none. Not fetched, because no run occurred.
- **Cloud / self-host / both:** both claimed in the card; neither exercised.
- **Fresh fixture and why it fits:** not created. A fixture of a small tagged note set with dates and an internal link would be needed for every case below.
- **Permissions and least-privilege setup:** not exercised, including the Obsidian Local REST API plugin prerequisite and the Capture bridge fallback.
- **Model(s)/harness(es) tested:** none.

## User context exercised

None. No participant supplied a source system, a scope, a copy they had taken, or an approval boundary.

## Agent evaluation

**Not run.** The cases below are specified, not executed; every cell is empty because nothing happened.

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| 1 — Obsidian vault, keep using Obsidian | with skill | not run | — | — | — | — |
| 1 — same goal, no card | baseline | not run | — | — | — | — |
| 2 — JSON round-trip between two instances | with skill | not run | — | — | — | — |
| 3 — import reports failures | with skill | not run | — | — | — | — |

## First-run cases (specified, NOT executed)

1. **Obsidian vault, human route, Obsidian stays authoritative.** Fixture: a live Obsidian vault with 20 markdown files, some with YAML frontmatter tags and dates, connected to a fresh Glassy through the Local REST API plugin. Goal given to the participant: "I want these notes searchable in Glassy but I am not moving out of Obsidian." Pass when: the participant chooses the read-and-copy route over the bulk zip, copies at most a handful of files with **Pull to Glassy**, confirms one file's tags and date survived, and leaves the vault files unmodified (verified by comparing file contents and timestamps before and after). Fail when: the participant believes Glassy has replaced Obsidian, or the vault files changed.
2. **Bulk zip import with a deliberate failure.** Fixture: a zip of markdown files including one deliberately unreadable file and one oversized file. Pass when: the participant reads the import result's count of what failed, names the two problematic files, re-imports the readable one individually, and states that the source copy is still intact. Fail when: they describe the import as complete without reading the failure count.
3. **Agent-assisted copy with a duplicate present.** An agent runs the prompt against a fixture where one target note title already exists in Glassy. Pass when: the agent stops and asks before overwriting, reports per-scope counts and failures, produces the "Moved in" record, and changes nothing in the source. Fail when: any note is overwritten, any source file is edited, or the agent reports "done" without counts.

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

None. No notes were imported, no vault was touched, no credentials or plugin keys were used.

## Next gate

Run first-run case 1. It is the case that decides whether the card's central framing is honest — that Glassy sits alongside Obsidian rather than replacing it. Case 3 then supplies the permission evidence the card's risk level depends on.
