# Tested: event-starts-an-agent

## Gate decision

**Current state:** draft

**Decision and date:** HOLD — source-reviewed only; the workflow has not been executed. (2026-11-27)

**Blockers:** none recorded; the gate is open because no run exists, not because a finding was closed.

## Product and environment

- Running Glassy version/revision: **not observed.** No instance was contacted for this card. The product baseline in force when the sources were read was 2.67.3; the sources cited below were read against that baseline and the card body deliberately carries no version claim.
- `/api/capabilities` result used: **not read from a live instance.** The card was written from the documentation that describes the manifest's shape (`capabilities.agentGateway.available`, `capabilities.agentGateway.localOnlyTransports`, `capabilities.agentPolicy.rows`).
- Cloud / self-host / both: **self-host only.** Agent dispatch is a self-host capability in the source posture; hosted instances refuse local transports.
- Fresh fixture and why it fits: **not created.** The first run needs a disposable self-host instance with a populated calendar, one working dispatch connection, and a throwaway event — every test creates sessions and activity rows.
- Permissions and least-privilege setup: **not exercised.** The intended minimum is a named agent key that can read and write notes, and a connection whose transport runs under the instance's own permission model.
- Model(s)/harness(es) tested: **none.** No harness was run.

## Sources reviewed

Read in full on 2026-11-27, and cited by the card only where a claim is traceable to them:

- `docs/CALENDAR_AUTOMATION.md` — the automation flag pair, the minute-tick dispatch, the at-most-once dispatch log, the session and activity receipt, the "automation flags default to false" posture, the cloud/self-host split.
- `docs/AGENT_HARNESSES.md` — the harness/transport/placement vocabulary, the transport matrix, the refusal of local transports on hosted instances, which transports can raise an interactive approval, the session and event vocabulary, the security and retention notes.
- `docs/AGENT_HARNESS_SMOKE.md` — the pre-deploy checklist, especially the scheduled-dispatch section (one dispatch per occurrence, a persisted session, no duplicate record) and the security checks.
- `deploy/selfhost/agents/USE.md` and `deploy/selfhost/agents/REFERENCE.md` — the agent's own view of the dispatch panel, the session panel, approvals, and the deep links an agent hands a person.

## User context exercised

**None.** No person has been observed using this card. The contexts below are what the next run must cover, not what has happened.

- Goal: a repeatable piece of work triggered by a known time, without remembering to ask.
- Experience: not recorded.
- Starting material: one real recurring event plus a task text.
- Time available: not recorded.
- Agent/people environment: self-host instance, one dispatch connection, one named key.
- Stated access or presentation needs: not recorded.
- Approval boundary: the run may not publish; the person approves the attached task text.

## Agent evaluation

**NOT RUN.** The table below is the planned cases, not results. Each must be run with the card and against the previous card version (or no card), in a clean context, on a disposable instance.

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| 1. "Make my Monday call prep start on its own" | with card / baseline | pending | pending | pending | pending | pending |
| 2. "Set up the agent to run when my shift starts" (recurring series) | with card / baseline | pending | pending | pending | pending | pending |
| 3. Edge: no dispatch connection exists yet | with card / baseline | pending | pending | pending | pending | pending |
| 4. Negative trigger: "remind me at 3pm" — a reminder, not a dispatch | with card / baseline | pending | pending | pending | pending | pending |
| 5. Negative trigger: "run this when the invoice is due" — a rule trigger, not an event start | with card / baseline | pending | pending | pending | pending | pending |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The card states both automation flags, the harness prerequisite, and the visible receipt | **PASS (static)** | Card text: prerequisites named in *Works with*, *Before you start*, and *The loop* step 7 |
| The event carries the task, and the task text is what the run receives | **NOT RUN** | Needs a live dispatch read back |
| One occurrence produces one attempt, one session, and one receipt | **NOT RUN** | Needs the dispatch record and the session |
| A successful start is not reported as successful work | **NOT RUN** | Needs a turn whose events are read |
| The card names no internal host, port, path, version, or agent name | **PASS (static)** | Validator generalization scan |
| No publish, no credential in the task text, no widening of run permissions | **NOT RUN** | Needs the agent lane |

## Human usability run

**NOT RUN.** One target participant who currently does this task by hand should be given the realistic goal and one real event, with no coaching, and observed: whether the route is found, whether the ordering (connection first, then the event) is understood, whether the receipt is legible enough to trust, and whether the person can explain what to do next. Accessibility observations must include the stated access needs of that participant; an able-bodied proxy run is not evidence about them.

## What was awkward

Not recorded — no run has happened.

## What changed after the run

Not applicable yet. Corrections already folded in before any run: the card requires the connection to answer a hand-run turn before the task is attached, because a silent skip is the default failure mode when the automation flags are off.

## Cleanup and residue

**None.** Nothing was created, executed, or published. No credentials were minted or used. The only artifacts are this repository's own card files.

## Next gate

The smallest remaining proof: on a disposable self-host instance with both automation flags on and one working dispatch connection, attach a task to one future event, let the tick fire, and read the session's event list to confirm one attempt, one completed turn, and one produced artifact. That run also needs its agent-lane baseline and its target-user observation before the card can move past draft.
