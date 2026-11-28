# Evidence and trust

This library separates “written clearly” from “proven to work.” The status is the honest boundary.

## What the statuses mean

| Status | What it means | What it does not mean |
|---|---|---|
| **Draft** | The workflow is written and source-reviewed. The shape, routes, and artifacts are present. | It has not necessarily been run end to end on fresh data. |
| **Agent-tested** | An agent ran the claimed route with a trace, artifact, permission check, and cleanup record. | A person in the target situation has not necessarily completed it. |
| **Human-tested** | An independent person completed a realistic task and could explain the result and next step. | It may still need re-verification after a product change. |
| **Published** | The claimed gates pass and the evidence is linked from the card. | It is not a guarantee for every environment or access need. |
| **Needs-reverify** | A relevant product capability, route, or prerequisite changed. | The old evidence is not deleted; it is historical. |

## The evidence lanes

A card can be strong in one lane and weak in another. Do not collapse them.

1. **Static structure:** required sections, metadata, links, and catalog reconciliation.
2. **Product truth:** the described surfaces, tools, and prerequisites exist in the claimed environment.
3. **Agent execution:** the route ran, produced the artifact, respected permissions, and cleaned up.
4. **Accessibility:** the claimed route was tested with the stated needs; a sighted, speaking proxy is not an accessibility test.
5. **Human usability:** an independent person completed a realistic task and could explain the artifact and next step.

## How to read a TESTED file

Each workflow has a `TESTED.md` beside it. It records:

- the environment and product revision used;
- whether a live instance was contacted;
- what was actually run and what was not;
- the artifacts and permissions observed;
- the access/presentation evidence, if any;
- the cleanup and remaining risks.

“Not run” is an honest entry. It is not a defect to hide.

## What we will not do

- Call a source-reviewed draft “tested.”
- Present a proxy agent run as a human usability test.
- Turn a planned test into a current pass.
- Use a synthetic quote, screenshot, or outcome as proof.
- Remove a known failure from the record to make a page look finished.

## What you can do

Use a draft to get work done, but keep your own judgment. If you need a higher level of assurance, look for a card whose evidence record names the route you are taking and the environment you are using.

If a card fails, record the exact step, the artifact you expected, what appeared instead, and your environment. That report is more useful than “it did not work.”

[Read the evaluation process](../guides/evaluation-process.md) · [See the examples](showcase.md) · [Browse workflows](../INDEX.md)
