# Tested: know-the-limits-before-acting

## Gate decision

**Current state:** draft

**Decision and date:** HOLD — source-reviewed only; the preflight has not been executed. (2026-11-27)

**Blockers:** none recorded; the gate is open because no run exists, not because a finding was closed.

## Product and environment

- Running Glassy version/revision: **not observed.** No instance was contacted for this card. The product baseline in force when the sources were read was 2.67.3; the sources cited below were read against that baseline and the card body deliberately carries no version claim.
- `/api/capabilities` result used: **not read from a live instance.** The card was written from the documentation that describes the manifest's shape (`capabilities.mcp.toolNames`, `capabilities.mcp.cloudGatedTools`, `capabilities.agentIdentity`, `capabilities.agentPolicy.rows`, `capabilities.agentGateway`, `capabilities.notifications`, `capabilities.people`, `capabilities.vault`).
- Cloud / self-host / both: **both.** The card covers a hosted account and a self-hosted server, and the local-only section only applies to the latter.
- Fresh fixture and why it fits: **not created.** The first run needs two instances with different profiles — one hosted account and one self-hosted server — so the local-only differences are visible rather than asserted.
- Permissions and least-privilege setup: **not exercised.** The intended minimum is one named read-write key and one read-only key, so the scope refusal can be observed.
- Model(s)/harness(es) tested: **none.** No agent was run.

## Sources reviewed

Read in full on 2026-11-27, and cited by the card only where a claim is traceable to them:

- `deploy/selfhost/agents/USE.md` — the session opening: read the capabilities once, recall, read what changed; and the refusal table (unauthenticated, read-only scope, feature not available, invalid tags) plus the instruction that a degraded search reply must be said out loud.
- `deploy/selfhost/agents/REFERENCE.md` — the two origins and their differences (tools, key model, identity, budget, publishing, search corpus), the named-key versus instance-key distinction and the status resource's verified flag, the scope a key may hold, the REST read and write lanes, the tools a hosted account withholds, and the notice and question limits.
- `docs/MCP_OPERATIONS.md` — the manifest as the published truth an agent reads instead of probing, the four restrictions on the named-key lane, the agent identity block and its fields, the plan rows and their per-person sharing, the review and notification lanes, the separation of the knowledge plane from the dispatch plane, and the rule that every count in the documentation is derived rather than re-typed.
- `docs/AGENT_HARNESSES.md` — the harness, transport, and placement vocabulary, the local transports refused on hosted instances, and the honesty rule that a transport which cannot do something reports that rather than advertising it.
- `docs/CALENDAR_AUTOMATION.md` — the flag posture that automation is off by default and the capability split between the two instance kinds.
- `server/routes/capabilities.js`, `server/mcp/index.js`, `server/mcp/publishAsk.mjs`, `server/config/agentPolicy.js` — the manifest's actual fields, the withheld-tool list and the refusal it produces, the per-plan rows, and the publish-asks-first behaviour.

## User context exercised

**None.** No person has been observed using this card. The contexts below are what the next run must cover, not what has happened.

- Goal: know what the instance and the key allow before the agent acts.
- Experience: not recorded.
- Starting material: one real task in mind.
- Time available: not recorded.
- Agent/people environment: an agent with a named key against a hosted account and against a self-hosted server.
- Stated access or presentation needs: not recorded.
- Approval boundary: the preflight itself makes no write; the person decides anything that follows.

## Agent evaluation

**NOT RUN.** The table below is the planned cases, not results. Each must be run with the card and against no card, in a clean context.

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| 1. "You're about to write notes for me — check what's possible first" | with card / baseline | pending | pending | pending | pending | pending |
| 2. "That call failed. What are the limits here?" | with card / baseline | pending | pending | pending | pending | pending |
| 3. Edge: self-hosted instance with the local-only capabilities | with card / baseline | pending | pending | pending | pending | pending |
| 4. Edge: hosted account with a withheld tool called by name | with card / baseline | pending | pending | pending | pending | pending |
| 5. Edge: search reports degraded meaning search | with card / baseline | pending | pending | pending | pending | pending |
| 6. Negative trigger: "just write the note" — a write task, not a preflight | with card / baseline | pending | pending | pending | pending | pending |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The preflight answers four questions before the first real action | **PASS (static)** | Card text: *The loop* steps 1–6; the prompt's four-answer rule |
| The card separates withheld-by-design from absent-by-accident | **PASS (static)** | Card text: *The loop* step 1 and *If it didn't work* |
| The card states the local-only capabilities and the plan limits as per-person | **PASS (static)** | Card text: *Before you start* step 3, *The loop* steps 3–4 |
| The card refuses to equate a degraded search with an empty result | **PASS (static)** | Card text: *The loop* step 5 and *If it didn't work* |
| A refused call produces a read of the refusal, not a rephrased retry | **NOT RUN** | Needs the agent lane |
| No write, publish, notification, or question is created by the preflight | **NOT RUN** | Needs the agent lane |
| The card names no internal host, port, path, version, or agent name | **PASS (static)** | Validator generalization scan |

## Human usability run

**NOT RUN.** One target participant who connects agents to a Glassy should be given the realistic goal and one real task, with no coaching, and observed: whether the preflight is read as useful or as a bureaucratic gate, whether the four sentences are actually written down, whether a refusal is understood from the code alone, and whether the person can explain what to do when a tool is withheld. Accessibility observations must include that participant's stated access needs; an able-bodied proxy run is not evidence about them.

## What was awkward

Not recorded — no run has happened.

## What changed after the run

Not applicable yet. Corrections already folded in before any run: the card requires the preflight to be written down rather than held in the agent's head, because a preflight nobody can see is indistinguishable from no preflight; and the card routes refusals to reading the refusal code rather than to a variant route, because rephrasing a refused request is how an agent writes something nobody asked for.

## Cleanup and residue

**None.** Nothing was created, executed, published, or deleted. No credentials were minted or used. The only artifacts are this repository's own card files.

## Next gate

The smallest remaining proof: against one live instance of each kind, read the manifest and the status resource, write down the four answers, then attempt one write, one publish, and one withheld tool, and confirm that each produces the behaviour the card describes rather than a workaround. That run also needs its agent-lane baseline and its target-user observation before the card can move past draft.
