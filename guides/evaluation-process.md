# Evaluation process — from draft to published workflow

## Gate model

| State | Meaning |
|---|---|
| **Draft** | Authored; may contain untested claims. Not linked from the published index. |
| **Agent-tested** | Structure, triggering where applicable, execution trace, artifacts, permissions, and cleanup pass on the claimed environments. |
| **Human-tested** | An independent participant in the target situation completed the realistic task and could explain the result/next step. |
| **Published** | All claimed gates pass, no blocker/major finding remains open, and the catalog links the proof. |
| **Needs-reverify** | A relevant product capability, route, or prerequisite changed. Existing evidence stays historical until rerun. |

A proxy agent run is useful evidence, but it is **not** a human stranger test. A future test plan is not a current pass.

## 1. Preflight — static and product truth

Run:

```bash
python3 scripts/validate_cards.py
python3 -m unittest scripts/test_validate_cards.py -v
```

Review the running Glassy's `/api/capabilities`, environment, permissions, and required seats/tools. Record the version/revision in `TESTED.md`, not in the card's narrative.

Check:

- One coherent job and a specific description/trigger boundary
- Required sections and route default
- No internal hosts, keys, task IDs, or version-dependent prose
- Linked resources exist and are one level deep where practical
- Claimed capabilities exist for the selected user environment
- Base route is accessible without optional AI/agent features

## 2. Agent evaluation — behavior, trace, and artifact

Start with **2–3 realistic cases**, varying phrasing and context. Include one edge case. When implicit invocation matters, add positive and near-miss negative trigger cases.

Run each case in a clean context:

- **With the skill**
- **Without it** for a new skill, or **with the previous version** for a revision

Capture:

- Selected skill and route
- Tool calls and their order
- Questions asked and whether they changed the route
- Artifacts and read-back evidence
- Permission/scope behavior and external side effects
- Errors, retries, and thrashing
- Duration and token usage when available
- Created test data and cleanup

Write assertions that are observable. Use code for file existence, counts, schema, links, permissions, and hashes. Use human or independent rubric review for clarity, tone, design quality, and whether the result is actually useful. Require evidence for every PASS.

Compare what the skill buys against its time/token cost. Remove assertions that pass identically with and without the skill; they do not demonstrate value.

## 3. Independent content/design review

A reviewer other than the author uses `templates/REVIEW.md` and records findings by severity:

- **Blocker:** untrue/unsafe, impossible prerequisite, no working core path, or wrong artifact.
- **Major:** target users cannot reasonably select, complete, understand, or recover from the loop.
- **Minor:** polish or local clarity with no material completion impact.

The reviewer examines the card and the evidence, not just the final artifact. Authors do not clear their own findings.

## 4. Human usability evaluation

Recruit for the **real situation**, not a convenient demographic label. Give a realistic goal and starting material; do not give a click script or coach through the card.

Observe and record:

- Core task completion, with or without help
- Time and backtracking
- Wrong route/choice and why it made sense to the participant
- Questions and pauses that reveal missing guidance
- Whether the participant can show the artifact and explain what to do next
- Comprehension, jargon, tone, and trust
- Stated access needs and barriers
- Optional single ease question (1–7), used as feedback rather than a scientific score

One observed target-user run can expose the first blockers; it does not establish statistical reliability. Iterate until no blocker/major issue remains for the claimed audience. Broaden the contexts tested only when the card claims to support them.

## 5. Gate decision and publication

**HOLD:** no adequate evidence yet, or an external prerequisite is missing.

**REWORK:** evidence found a blocker/major defect. Name the smallest correction and rerun the affected lane.

**READY FOR HUMAN TEST:** static, product, and agent lanes pass; no unresolved blocker/major design finding.

**READY TO PUBLISH:** the human lane also passes; the independent reviewer clears the findings; the index/catalog can be generated; Learn/showcase links resolve.

Do not average away a blocker with a numeric score. The gate table and findings are the verdict.

## 6. Regression and re-verification

Add every real failure as a targeted case. On a relevant product change, mark the card `needs-reverify`, rerun the affected environment/route, and keep the old `TESTED.md` as dated evidence.

A scheduler saying “test ran” is not the artifact. Check that the current review file, trace, assertions, and observed outputs actually exist.
