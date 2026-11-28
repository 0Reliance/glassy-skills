# Evidence — Work here, answer there

**Status:** draft / HOLD.
**Product review:** current cloud+home publish-question and Cloud Sync behavior was source-reviewed on 2026-11-27.
**Execution:** NOT RUN. No paired-instance sync, synced answer, origin execution, publication, or target-user observation is claimed.

## First-run cases

- **Safe base case:** private origin item → question syncs → Keep private answered on the other instance → origin applies it → both sides agree.
- **Origin-local case:** answer on the origin and verify direct execution.
- **Delayed case:** origin unavailable/busy; answer remains queued and applies on a later sync without duplicates.
- **Conflict case:** two answers resolve to the later answer with deterministic tie behavior; a later Keep private does not unpublish an earlier public item.
- **Negative case:** missing sync lane or read-only key produces an explicit stop rather than a duplicate or false success.

## Required evidence

- Current revision and capability/sync configuration on both instances.
- Origin and answering-instance identity, exact artifact, question, and answer ids.
- Trace and timestamps for write, question sync, answer, origin execution, and read-back.
- Public/private state at the origin and matching review state on both sides.
- Permission behavior, time, errors, accessibility observations, and cleanup.
- Agent runs with the card versus no card or its previous version; independent target-user observation.

## Review correction

The first authoring pass incorrectly reframed this as saving an answer from another tool into a note. The current card and prompt were rewritten around the actual synced publish-decision loop. This correction is a static/content improvement only; the corrected loop remains NOT RUN.
