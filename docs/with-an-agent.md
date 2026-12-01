# Use it with an agent

An agent can gather, draft, organize, and check. You still decide what matters and what leaves your workspace.

This guide applies to any agent that can read the workflow and call Glassy tools. The card is the source of truth; this page is the safe way to hand it over.

## Before you start

- Give the agent the [glassy-agent skill](../agent-skills/README.md#start-with-the-core-four) once. It carries the house rules for working in anyone's Glassy, so each prompt can stay about its own job.
- Open the workflow card and find its **Agent prompt** link.
- Know whether you are on hosted Glassy or a self-hosted Glassy.
- Know what the agent may read and what it may write.
- Decide the approval boundary: ask before every write, or ask only before publishing, deleting, spending, or changing shared state.
- Never paste an API key into chat. A named agent key is configured by the workspace owner and used by the agent, not displayed in the conversation.

## The hand-off

Give the agent this, in your own words:

```text
Read this workflow: <link to the card>

My current context:
- Goal:
- Environment: hosted / self-hosted / both
- Starting material:
- Time available:
- Agent access: read-only / may write / may ask for review
- Approval boundary:
- Access or presentation needs:

Before acting, read the running Glassy capabilities and tell me:
1. which tools you have here,
2. what this key may do,
3. what the plan or workspace allows,
4. what is degraded right now.

Use the card's default route. Stop and ask if a step would publish, delete, overwrite my work, spend money, change shared state, or send anything outside Glassy. When finished, give me the artifact link and a receipt that separates what you checked from what you did not.
```

If the card has its own `prompt.md`, use that instead of writing a prompt from scratch. It carries the same contract with the exact task.

## What the agent should do first

A useful agent begins with a capability preflight, not a confident answer:

1. Read `glassy://status`: its own name (and whether it is verified), which Glassy this is, and its limits there.
2. If it can make web requests, read the full capability manifest at `/api/capabilities`.
3. Check the environment: hosted, self-hosted, or both.
4. Notice anything degraded or unavailable.
5. State the limits in plain language.

If the agent cannot do this, do not give it broader access to compensate. Use the no-agent route.

## What stays human

These actions need your explicit approval, regardless of how helpful the agent is:

- publishing or making something public;
- deleting or permanently removing work;
- overwriting someone else’s material;
- spending money;
- changing shared state, admin settings, or another person’s access;
- sending anything outside Glassy;
- making a final decision that changes a person’s rights or access.

A read-only key can still prepare a draft. That is often the best first job.

## Read the receipt, not the confidence

Ask for five lines:

- **Done:** what was produced.
- **Where:** the link or title you can open.
- **Checked:** the artifact, permission, and side effects the agent verified.
- **Not checked:** what remains unverified.
- **Open:** what needs your decision next.

A receipt that lists tool calls instead of results is a log, not proof.

## Hosted and self-hosted are not interchangeable

The same card may work in both environments, but the tools and approval flow can differ.

- Hosted Glassy may limit tools, keys, messages, or paid actions by plan.
- A self-hosted Glassy may expose People, local dispatch, and local runtimes that a hosted account withholds.
- Publishing may ask the owner on hosted Glassy and follow the operator’s configured policy on a self-hosted instance.
- A named key identifies the agent; it does not make the agent a person, an admin, or the owner.

The card states its environment and prerequisites. When in doubt, read the running capability manifest instead of assuming the two environments behave alike.

## If the agent gets stuck

- If an action is refused, read the refusal before changing the request.
- If a tool is missing, use another supported route or stop. Do not invent a workaround that widens access.
- If search is degraded, do not report “nothing exists.” Use the card’s browse or text route.
- If the artifact is missing, the job is not done. Ask for the title and link and open it yourself.

[How a workflow works](how-workflows-work.md) · [Evidence and trust](evidence.md) · [Choose a workflow](choose-a-workflow.md)
