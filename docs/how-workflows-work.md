# How a workflow works

A workflow is a complete loop for one job. It is written for a person with a fresh workspace and no private context, and for an agent that may be asked to help.

## The shape of a card

| Part | What it answers |
|---|---|
| **Promise** | What will be true when this is finished? |
| **For** | Who is this for, and when should they use a different card? |
| **Works with** | Cloud, self-host, AI, agent, and People prerequisites |
| **Where in Glassy** | Which parts of Glassy the loop uses |
| **Choose your way** | Which path fits the current situation, and what is the default |
| **Before you start** | The smallest set of prerequisites |
| **The loop** | Ordered actions, each with its artifact |
| **You end with** | What should exist at the end, and where |
| **Customize** | Choices that change the work without changing the promise |
| **Done when** | A result you can independently check |
| **Variants** | Useful forks that are not in the route table |
| **If it didn’t work** | The symptom and the next useful action |
| **Do not** | The mistakes that would break the result or the user’s control |
| **Agent prompt** | The exact task to give an agent when one participates |
| **Evidence** | What has and has not been run |

## Routes are context-sensitive

A route changes for facts that change the work:

- the environment: cloud, self-host, or both;
- the assistance: no agent, read-only agent, or agent that may write;
- the people: just you, or a group with seats and permissions;
- the time: a full sitting, or the reduced route;
- the starting material: empty, a few notes, or an existing library;
- a stated access or presentation need.

The card does not assign you a permanent type. It asks for the fact that changes the route and then proceeds with a default.

## The artifact is the point

“I opened search,” “the agent answered,” and “the button said saved” are not artifacts.

A note, a board, a document, a decision record, an assignment, a receipt, or a reading pile is an artifact. Open it and check it. If you cannot find it, the loop is not finished.

## Status is evidence, not decoration

- **Draft:** authored and source-reviewed. Untested claims remain possible.
- **Agent-tested:** an agent ran the route and left a trace, artifact, permissions check, and cleanup record.
- **Human-tested:** an independent person completed a realistic task and could explain the result.
- **Published:** all claimed gates pass and the evidence is linked.
- **Needs-reverify:** the product or prerequisite changed; the old evidence is historical.

A proxy agent run is not a human test. A future test plan is not a current pass.

## What the agent prompt is for

`prompt.md` is the exact task contract for an agent. It carries the selected context, capabilities, artifacts, verification, and stop conditions. It is not a secret second workflow; it is the same loop with the agent’s responsibilities made explicit.

Use it when you want the agent to:

- gather material;
- draft an artifact;
- run a capability preflight;
- propose a decision;
- leave a receipt.

You still approve anything that publishes, deletes, spends, changes shared state, or leaves Glassy.

## How to tell whether a card helped

Compare the result with the no-skill path: doing the same job without the card or with the previous version.

A useful card reduces hesitation, wrong turns, or missing artifacts without adding unnecessary ceremony. A card that merely restates the interface is not doing enough.

[Read the evidence process](evidence.md) · [Use an agent](with-an-agent.md) · [Browse workflows](../INDEX.md)
