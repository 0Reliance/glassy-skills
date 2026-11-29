---
name: publish-without-a-surprise
description: Publish work without an agent surprising anyone — on our cloud an agent's publish waits for your yes, and on a paid plan you can let one trusted key publish on its own. Use when deciding what may go public, when an agent wants to publish, or when you want to trust one agent with publishing.
compatibility: Glassy cloud or self-host. Needs a named agent key. Whether publishing is available, and whether an agent asks first, depend on the instance and plan — read the capability manifest and your plan page rather than assuming.
metadata:
  status: draft
  family: working-with-agents
  works_with: cloud,self-host
  requires: agent
  capabilities: publish,decisions,notes,documents,agent-keys
  time_minutes: "15"
  risk: high
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# Publish without a surprise

**Promise** — "Nothing an agent makes public reaches the world without my yes — unless I have deliberately given one trusted agent that job."

**For** — You want an agent to be able to publish, and you want to be certain what happens before anything goes out. If the agent has no name yet, start with give-your-agent-a-desk. If the open question is how much else it may do, use the-trust-ladder. If you want rules written down for it, use house-rules-for-an-agent.

**Works with** — our cloud, your machine, or your own server. **Plans are not identical here, so do not guess.** On our cloud, whether publishing is available at all depends on your plan; whether an agent asks first or publishes straight away depends on your instance's rule for publishing, and on whether you have set that agent's key to publish without asking. On a self-hosted Glassy, publishing is available and the instance's own rule applies. Read the manifest and your plan page; a refusal names the reason.

**Where in Glassy** — Decisions · Agent keys settings · Public Window · Notes · Documents · plan and settings pages

## What actually happens

| Where you are | What an agent's publish does | What you control |
|---|---|---|
| Our cloud, and your plan includes publishing | The item is saved **private** and becomes a question in Decisions: publish it, or keep it private. Your answer does the publishing. | The answer, and whether one key may publish without asking |
| Our cloud, and your plan does not include publishing, or is not currently active | The publish is refused. Nothing goes out, and nothing is saved public. | Your plan |
| A self-hosted Glassy | Publishing is available, and the instance's own rule for agents applies. What "public" means there is yours to set: the public window can be left members-only or opened. | Your instance's settings |

**Plans differ, and the difference matters here.** Three things are separate and can each be true or false on their own: whether publishing is available to you at all; whether an agent asks before it publishes; and whether you may let one key publish without asking. The per-key trust — letting a trusted agent publish on its own — is a paid-plan feature on our cloud, and it only appears where an agent would otherwise ask. Read your manifest and your plan page rather than carrying an assumption across.

**Default:** nothing an agent writes is public until you say so. The ask is the normal path, not a failure.

## Choose your way

| If this is true now | Use this path |
|---|---|
| You publish by hand today | Base loop below; keep publishing as your decision |
| An agent wants to publish something on a schedule | Ask route, with a standing rule in its house rules |
| You have one agent you fully trust with publishing | Per-key trust route — a paid-plan feature on our cloud, and only where an agent would otherwise ask. Check your own key list for the setting before you plan around it |
| You publish for other people too | Check the audience rule before you trust an agent with it |
| The agent already published something you did not want | Unpublish first, then read the recovery section below |

**Default:** the base loop. Ask only for missing information that changes which path is safe.

## Before you start

1. A named agent key for the agent in question.
2. Your instance's capability manifest and your plan page. Together they tell you whether publishing is available, whether an agent asks first, and whether a per-key publish-without-asking setting exists for you.
3. One item you would be comfortable publishing, so the first run is not the risky one.

## The loop

1. **Decide what "published" means to you.** Something the world can read, or something your own people can read. These are different, and on a self-hosted instance the second is often what you actually get. *Artifact: one stated meaning.*
2. **Agent → write it privately first.** Everything starts private. *Artifact: one private item.*
3. **Agent → ask, using a real question.** The question carries the item so you can open it, and each choice carries its consequence: what happens if you publish, what happens if you keep it private. A question with one option is not a question. *Artifact: one question with two or more choices and their consequences.*
4. **You → answer in Decisions.** Your answer performs the publishing; the agent does not publish it afterwards on its own. *Artifact: your answer.*
5. **Agent → read back the published state.** Open the item and confirm it is public and that it says what you approved. Publishing is not attributed as an edit, so the last edit shown will not be the publish. *Artifact: one verified public state.*
6. **If you want one agent to publish without asking**, set that on that agent's key alone — never account-wide, never on a key you have not watched publish once. It is a per-key setting you can take back. *Artifact: one keyed setting.*
7. **You → review after the first one.** Read what the trusted agent published. If it was not what you would have published, take the setting back. *Artifact: one review.*
8. **You → keep un-publishing easy.** Publishing can always be undone; know how before you need it. *Artifact: one known route back.*

## You end with

One stated meaning of "published" · one private item · one question with choices and their consequences · your answer in Decisions · one verified public state · one per-key setting, if you chose one · one review of the first trusted publish · one known route to un-publish.

## Customize

- **Who may publish** — default: you, by answering. One trusted key is the exception, not the start.
- **How many choices** — default: publish, or keep private. The two real answers.
- **What the consequence line says** — default: what each answer actually does to the item and who can see it afterwards.
- **The review rhythm** — default: read the first one, then check periodically while the trust stands.
- **Audience** — default: your own people on a self-hosted instance; the open web only when that is the point.
- **How the choice is presented** — default: two choices, each with a one-line consequence, in plain words. No colour or icon carries the meaning; the words do. If you want one choice instead, decide it yourself rather than letting the agent assume.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

One item went out only after you answered, the published state was read back and confirmed, and any per-key trust you granted is on one named key that you have reviewed once.

## Variants

- **A scheduled publishing agent** — ask route plus a standing rule; still your answer each time, and the rule says what may go out without a fresh question.
- **One trusted key** — per-key publish-without-asking, where your plan and instance offer it. Name the key in your house rules so it is visible which agent has it.
- **Self-hosted instance** — check what your public window actually exposes before you call anything public; a members-only window and an open one are not the same promise.
- **No agent** — publishing is yours; this card still tells you what the agent would have done.
- **You decide in your own time** — the item stays private and waits; unpublishing stays available afterwards either way. Nothing about the promise changes when you answer late.

## If it didn't work

- **What the user sees:** a refusal, or a question that never appears, or an item that is public when you expected it to wait.
- **What to do:** read the refusal literally — it names the reason, whether that is a plan that does not include publishing or an instance rule. If a publish was refused because it went out through a path that cannot ask, the fix is to publish through the agent connection, which can ask. If an item is public that should not be, unpublish it first and correct the rule afterwards; the publish is reversible, so undo before you investigate.
- **No question appeared and nothing is public.** The agent saved it private and the ask did not fit within how many questions can wait. The item is safe; the question may need to be re-raised, or you can publish by hand.

## Do not

- Grant publish-without-asking account-wide or to a key you have not watched.
- Assume one plan's rule is another's; read your own manifest and plan page.
- Assume the public window on a self-hosted instance is open to the world.
- Let an agent publish after you answered a different question.
- Treat a successful publish call as proof of what is visible; read the item.

## Agent prompt

If an agent performs any step of this card, use [prompt.md](prompt.md). It must write privately first, ask with real choices and consequences, and never publish on its own unless the person has granted that key the trust.

## Evidence

See [TESTED.md](TESTED.md). Source-reviewed against the current product documentation and a live instance's capability manifest; no run has been performed. This card stays a draft until the ask path and the per-key path are both exercised on the instance and plan being claimed.
