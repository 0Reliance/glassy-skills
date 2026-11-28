# Tested: <skill-name>

## Gate decision

**Current state:** draft · agent-tested · human-tested · published · needs-reverify

**Decision and date:** <one sentence>

**Blockers:** <none, or linked findings>

## Product and environment

- Running Glassy version/revision:
- `/api/capabilities` result used:
- Cloud / self-host / both:
- Fresh fixture and why it fits:
- Permissions and least-privilege setup:
- Model(s)/harness(es) tested:

## User context exercised

Record only context supplied for the scenario. Do not infer traits.

- Goal:
- Experience:
- Starting material:
- Time available:
- Agent/people environment:
- Stated access or presentation needs:
- Approval boundary:

## Agent evaluation

For each realistic case, compare with the skill against no skill or the previous version. Start with 2–3 cases, including one edge case. Add positive and negative trigger cases when implicit invocation matters.

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
|  | with skill / baseline |  |  |  |  |  |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The promised artifact exists and is reachable |  |  |
| Required steps occurred in the intended order |  |  |
| No out-of-scope write or permission escalation occurred |  |  |
| The output matches the user's selected context |  |  |

## Human usability run

Give the participant a realistic goal, not a list of clicks. Do not coach unless the run is stopped; record the help.

- Participant relationship to the target situation:
- Card/version:
- Core task completed without help:
- Time:
- Errors/backtracking:
- Questions that revealed missing guidance:
- Participant's explanation of what to do next:
- Single ease rating (1 = very difficult, 7 = very easy), optional and descriptive only:
- Direct observation/quote:
- Accessibility observations:

## What was awkward

Record the friction even when the run passed.

## What changed after the run

List the card edits and any new regression cases.

## Cleanup and residue

Name created artifacts and their final state. Confirm test credentials/keys were revoked where applicable.

## Next gate

Name the smallest remaining proof. Do not substitute a future test plan for a current pass.
