---
name: verb-led-skill-name
description: Say exactly what this skill helps someone finish and the situations/phrases that should trigger it. Include a near boundary when confusion is likely.
compatibility: State the Glassy environments, tools, permissions, or optional apps required. Keep under 500 characters.
metadata:
  status: draft
  family: personal-knowledge
  works_with: cloud,self-host
  requires: none
  capabilities: notes,search
  time_minutes: "10"
  risk: low
  owner: unassigned
  reviewer: unassigned
  last_verified: "YYYY-MM-DD"
---

# A clear, action-led title

## Promise

One sentence the reader can say after finishing: what changed, not which feature was used.

## For

Name a situation and goal, not a demographic stereotype. State who should use a different card.

## Works with

List cloud/self-host support, AI/agent requirements, group/seat needs, and the cheapest base path.

## Where in Glassy

Name the Glassy surfaces used. Do not turn this into a menu tour.

## Choose your way

| If this is true now | Use this path |
|---|---|
| No connected agent, or the user wants to do it directly | Base loop below |
| An agent may read and write | Guided/delegated variant |
| Several people need the result | Group variant; only if its prerequisites exist |
| A stated access need changes the presentation | Keep the same outcome; change the format or interaction |

**Default:** the base loop. Ask only for missing information that changes which path is safe or possible. Do not infer fixed user types.

## Before you start

1. Name the concrete prerequisite.
2. Name the starting material or fixture.
3. Name any permission or capability check.

## The loop

1. **Surface → action.** State what the person/agent does and what appears.
2. **Next surface → action.** Keep one action per step.
3. **Decision point.** Explain the default and why.
4. **Verify.** Read the actual artifact, not the success message.
5. **Close.** Record or present the result.

## You end with

Name every file/note/document/board/event/check-in that should exist and where the user can find it.

## Customize

- Give three to five meaningful choices, with defaults.
- Separate content choices from safety boundaries.
- **Access / presentation:** name the current stated needs and the equivalent text, non-speaking, reduced-choice, or other presentation route. Keep the promised artifact unchanged.

## Done when

One sentence the user can independently check.

## Variants

Offer only context forks not already covered in the route table. State what stays unchanged.

## If it didn't work

- **What the user sees:** name the condition.
- **What to do:** give a recovery path, not a diagnosis dump.

## Do not

- List only the mistakes that would materially weaken the outcome or violate control/privacy.

## Agent prompt

Link to [prompt.md](prompt.md) whenever an agent performs any step. The prompt must carry the selected context, required capabilities, output artifacts, verification, and stop/ask conditions.

## Evidence

Link to [TESTED.md](TESTED.md). Drafts remain unlisted from the published index until the evaluation gates pass.
