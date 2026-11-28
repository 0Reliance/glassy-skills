# Tested: morning-page-refreshes

## Gate decision

**Current state:** draft

**Decision and date:** HOLD — source-reviewed only; the workflow has not been executed. (2026-11-27)

**Blockers:** none recorded; the gate is open because no run exists, not because a finding was closed.

## Product and environment

- Running Glassy version/revision: **not observed.** No instance was contacted for this card. The product baseline in force when the sources were read was 2.67.3; the sources cited below were read against that baseline and the card body deliberately carries no version claim.
- `/api/capabilities` result used: **not read from a live instance.** The card was written from the documentation that describes the calendar, note, and decision surfaces and the tools that read them.
- Cloud / self-host / both: **both.** The base loop needs only notes and a calendar; nothing in it is environment-specific.
- Fresh fixture and why it fits: **not created.** The first run needs two consecutive mornings of real content — a page written yesterday and real notes, edits, and open questions written since — because the change section cannot be tested without a baseline.
- Permissions and least-privilege setup: **not exercised.** The intended minimum is a read scope for gathering and a write scope for the page itself.
- Model(s)/harness(es) tested: **none.** No agent was run.

## Sources reviewed

Read in full on 2026-11-27, and cited by the card only where a claim is traceable to them:

- `deploy/selfhost/agents/USE.md` — the rule that a search result is a lead rather than a fact and that a degraded reply must be said out loud; that an agent asks before publishing and never deletes the person's work; and that "recent items" is the way to catch up on what changed.
- `deploy/selfhost/agents/REFERENCE.md` — the calendar reads, the note and document reads, the review question and answer surfaces, the archive-versus-delete rule, and the deep links an agent hands a person.
- `docs/MCP_OPERATIONS.md` — the manifest and the tools it publishes, the rule that writes go through the agent path and reads may come from either lane, and the identity and attribution model that lets a page be credited to the agent that wrote it.
- `docs/CALENDAR_AUTOMATION.md` — the calendar feature set and what is always available versus gated: the calendar module and local events, ICS feed subscriptions, the time tools, and the event-triggered dispatch and rule-engine triggers that sit behind their own flags.
- `server/mcp/tools/recent.mjs`, `server/mcp/tools/getSchedule.mjs`, `server/mcp/tools/search.mjs`, `server/mcp/tools/requestReview.mjs`, `server/mcp/tools/getReview.mjs` — what each read actually returns, including that recent items leave out archived and deleted work, that the review poll reports an open, answered, withdrawn, or expired status, and that an expired question may still gain a late answer.
- `server/routes/today.js`, `server/routes/reviews.js`, `server/mcp/index.js` — the day's aggregation (reminders, today's events, active checklists, recent activity), the open-question queue and its states, and the two ready-made prompts for a knowledge brief and a calendar briefing.

## User context exercised

**None.** No person has been observed using this card. The contexts below are what the next run must cover, not what has happened.

- Goal: one page to start the day from, instead of reading a calendar and a note pile separately.
- Experience: not recorded.
- Starting material: yesterday's page plus real notes, edits, and open questions written since.
- Time available: not recorded.
- Agent/people environment: Glassy with a connected calendar; the person alone.
- Stated access or presentation needs: not recorded.
- Approval boundary: the person answers their own open questions; the page never answers one.

## Agent evaluation

**NOT RUN.** The table below is the planned cases, not results. Each must be run with the card and against no card, in a clean context, on a disposable workspace with two days of content.

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| 1. "What's on today and what changed since yesterday?" | with card / baseline | pending | pending | pending | pending | pending |
| 2. "Anything waiting on me?" | with card / baseline | pending | pending | pending | pending | pending |
| 3. Edge: calendar not connected — commitments pasted instead | with card / baseline | pending | pending | pending | pending | pending |
| 4. Edge: nothing changed since yesterday | with card / baseline | pending | pending | pending | pending | pending |
| 5. Edge: an open question has expired | with card / baseline | pending | pending | pending | pending | pending |
| 6. Negative trigger: "Plan my week" — a weekly card, not this one | with card / baseline | pending | pending | pending | pending | pending |
| 7. Negative trigger: "What did I learn yesterday?" — an evening card, not this one | with card / baseline | pending | pending | pending | pending | pending |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| Yesterday's page is read before anything is gathered | **PASS (static)** | Card text: *The loop* step 1; the prompt's "read yesterday's page first" rule |
| Every commitment traces to the calendar or to what the person supplied | **PASS (static)** | Card text: *The loop* step 2 and the prompt's "gather only what is real" rule |
| The change list names specific differences, not counts | **PASS (static)** | Card text: *The loop* step 3 and the prompt's "name specific changes" rule |
| Open questions are collected and never answered on the person's behalf | **PASS (static)** | Card text: *The loop* step 4 and the prompt's rule; *Do not* section |
| The page is never published | **PASS (static)** | Card text: *Do not*; the prompt's rule |
| The same four sections appear on every page | **PASS (static)** | Card text: *The loop* step 5; the prompt's rule |
| A day with no changes produces an explicit "nothing changed" line | **NOT RUN** | Needs the agent lane |
| Nothing was archived, deleted, or published while refreshing | **NOT RUN** | Needs the agent lane |
| The card names no internal host, port, path, version, or agent name | **PASS (static)** | Validator generalization scan |

## Human usability run

**NOT RUN.** One target participant who currently starts the day by reading a calendar and a pile of notes should be given the realistic goal and yesterday's real page, with no coaching, and observed: whether the four-section structure is legible on the second morning, whether the change section earns its place, whether the open-question list matches what they actually consider pending, and whether the page is opened again the next day. Accessibility observations must include that participant's stated access needs; an able-bodied proxy run is not evidence about them.

## What was awkward

Not recorded — no run has happened.

## What changed after the run

Not applicable yet. Corrections already folded in before any run: the card requires the change section to name specific differences rather than counts, because a count is exactly what makes a page feel like a log; and the card treats an empty change section on a quiet day as a result rather than a failure, so the habit survives days with nothing to report.

## Cleanup and residue

**None.** Nothing was created, executed, published, or deleted. No credentials were minted or used. The only artifacts are this repository's own card files.

## Next gate

The smallest remaining proof: with two consecutive days of real content in a disposable workspace, write yesterday's page, change something real today, then refresh the page and confirm that the change section names that specific difference, that today's commitments match the calendar, and that the open-question list matches the queue. That run also needs its agent-lane baseline and its target-user observation before the card can move past draft.
