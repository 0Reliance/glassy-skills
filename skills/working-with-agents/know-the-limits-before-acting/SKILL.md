---
name: know-the-limits-before-acting
description: Check what a Glassy instance actually offers before an agent acts on it — which tools exist, what the key may do, what the plan allows, and what is degraded right now. Use at the start of any agent session, and whenever an action is refused, before trying a different spelling of the same request. Not a card about deciding how much access an agent should have in principle.
compatibility: Glassy cloud or self-host. No agent is required to read the manifest; a person can check the same facts in Settings. The preflight needs one read of the instance's capabilities and one read of the agent's own identity.
metadata:
  status: draft
  family: working-with-agents
  works_with: cloud,self-host
  requires: none
  capabilities: notes,search
  time_minutes: "5"
  risk: low
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# Know the limits before acting

**Promise** — "Before the agent does anything, we both know what this Glassy can do, what it will refuse, and what it will ask me."

**For** — anyone about to let an agent act on a Glassy — a person running an agent session, or an agent about to write, publish, ask, or notify. The instinct to do this is right, and doing it in the wrong way (probing until something succeeds) is what produces writes nobody asked for. If you only need one specific action performed, use the card for that action instead of running a whole preflight.

**Works with** — any Glassy, hosted or self-hosted. The manifest is published by the instance and is the authoritative answer about that instance. **No agent and no AI is needed** to read it: a person can check the same facts in Settings → Connections → Connect your AI.

**Where in Glassy** — Settings → Connections → Connect your AI · the instance's capabilities manifest · the agent's own status resource · the Agents timeline

## Choose your way

| If this is true now | Use this path |
|---|---|
| You are starting an agent session | Full preflight below, once per session |
| You are a person checking before you connect something | Read the manifest yourself, then give the agent the answer |
| A call was refused and you want to try again | Refusal route below: read the refusal code, do not rephrase the request |
| The agent already ran a preflight in this session | Do not repeat it; act inside what it found |
| You are on a self-hosted server | Full preflight, and read the local-only section — your instance carries more than a hosted one |
| You are in a hurry | Minimum set: identity, tools, and the publish rule — the three that change what you may do |

**Default:** the full preflight, once per session. Ask only about missing information that changes which path is safe or possible.

## Before you start

1. **The instance:** the Glassy you are about to act on. Not the one you use for something else.
2. **The starting material:** one real task in mind. The preflight is about that task's requirements, not a general survey.
3. **The permission check:** which key the agent holds. A key scoped read-only answers every write with a refusal, and a named key behaves differently from a shared one.

## The loop

1. **Read the instance's capabilities once.** The instance publishes what it offers, its limits, and its tool list, and it names the tools it withholds by design — a withheld tool is absent from the list and refused by name, not missing by accident. Read it before the first call, not after the first failure. *Artifact: the capability facts for this instance.*
2. **Read the agent's own identity.** The status resource carries the agent's name, whether that name is pinned and verified or self-declared, and its scope. Verified means the instance resolved the name from a named key; self-declared means the client merely said so, and two clients saying the same name look alike to the person. *Artifact: the agent's identity and scope.*
3. **Read the plan's limits for this instance.** The manifest publishes the row that applies: how many agent keys you may hold, how many tool calls an hour across all of your agents, how many questions may wait for you, how many notifications a minute, and whether an agent's publish goes direct or asks you first. Limits are per person, not per agent — adding agents does not multiply them. *Artifact: the limits that apply.*
4. **Check the local-only section, if this is your own server.** A self-hosted instance carries capabilities a hosted account withholds: people and sharing tools, admin tools, image upload, the live vault bridge, and local agent runtimes whose tool output never leaves the machine. It also carries no hourly call allowance and no key cap. A hosted account inverts all of it. Never assume the two behave alike. *Artifact: the list of things this instance has that the other kind does not.*
5. **Check the degradation state.** If the instance reports itself degraded, or a search reply says meaning search is unavailable, that changes what an empty result means. Degraded is not the same as empty, and "nothing found" must never be reported as "nothing exists". *Artifact: the current degradation state.*
6. **Write down the four answers before acting.** Which tools exist here; what this key may do; what the plan allows; what is degraded. Four sentences. This is the whole preflight, and it is what you act inside.
7. **Act inside those answers.** Now write, search, ask, or notify. If the task needs something the preflight said was absent or withheld, stop and tell the person — that is a route change, not a phrasing problem.
8. **Re-check only when something changed.** A new key, a changed plan, a different instance, a refused call: re-read the affected part rather than the whole manifest.

## You end with

The four written answers (tools, key rights, plan limits, degradation state) · the manifest facts they came from · the agent's verified or self-declared identity · the instance's local-only capability list where it applies.

## Customize

- **Where the four sentences live** — the agent's own memory, a scratch note, or the top of the session log. Anywhere they survive the session.
- **How full the preflight is** — the minimum three (identity, tools, publish rule) on a busy day, the full set when the task touches publishing, notifications, people, or another instance.
- **Who runs it** — the agent runs it and reports; a person runs it and briefs the agent; or the person runs it once for a standing setup.
- **What to do with a withheld tool** — report it and offer the base route, or report it and stop. Either is fine; silently working around it is not.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

Four answers are written down for this instance and this key, the agent's identity is known to be pinned or self-declared, and the first real action stayed inside them — or a limitation was reported instead of worked around.

## Variants

- **No agent at all** — read the manifest and the settings panel yourself; the same four answers apply to anything you plan to do.
- **Several instances** — run it per instance. They differ in tools, keys, limits, and publish rule, and the differences are exactly the ones that bite.
- **A new key** — re-read identity and scope; the tools and limits have not changed.
- **A changed plan** — re-read the limits row; the tool list is usually unchanged.
- **A refusal** — read the refusal code against the table below instead of re-running the preflight.

## Accessibility

- The preflight is four sentences. Written down, it is read by a screen reader, spoken, or pasted into a chat — no panel navigation is required to know what the agent may do.
- The refusal table is text, so it can be looked up by code rather than by remembering a screen.
- If a capability is withheld from your instance, say which one and what to do instead; "not available" without an alternative strands the person.
- Nothing in the preflight depends on color, pointer precision, or an animation, and no step needs a screen you have already seen.

## If it didn't work

- **The manifest did not answer the question.** It publishes what the instance offers; it is not a complete catalog of every setting. Check the settings panel for the specific switch.
- **A tool is missing from the list.** It is withheld by design on this instance and refused by name if called. Use the base route, or move to an instance that offers it.
- **A write was refused with a scope error.** The key is read-only. Ask for a key with write access, or do the write yourself.
- **A publish was refused with a "needs your OK" style error.** On this instance an agent's publish is not direct. Publish through the agent path so the question is raised, and wait for the answer.
- **A call was rate-limited.** You hit the plan's hourly allowance, shared across all of your agents. The refusal says when the window rolls over; wait rather than retrying.
- **The name you expected is not the name in use.** The agent is signed as something else — two clients declaring one name look alike to the person. Fix the key, not the prompt.
- **Search returned nothing.** Check whether the instance reported degraded meaning search. If it did, search by exact words and report the degradation instead of claiming nothing exists.
- **The instance is not the one you thought.** Every fact above is per instance. Re-read the manifest where the action actually happens.

**Refusals worth knowing by name.** A refusal carries a code that says which of the four answers was wrong. Read the code; do not rephrase the request.

| What you see | What it means | Do this |
|---|---|---|
| The key is missing or was revoked | No valid key reached the instance | Ask the person for a current named key; do not fall back to their sign-in |
| The write was refused as read-only | The key's scope has no write | Ask for a key with write access, or do the write yourself |
| A tool is not available here | This instance withholds that tool by design | Use the base route, or move to an instance that offers it |
| The publish needs the owner's OK | On this instance an agent's publish asks first | Publish through the agent path so the question is raised, then wait for the answer |
| Public sharing is not available on this plan | On a hosted account, the plan decides whether publishing is allowed at all | Keep the item private; the refusal is the plan's rule, not a bug |
| A tag was refused | Nothing was stored — the write was rejected whole | Fix the named tag and send again |
| The call was rate-limited | The plan's hourly allowance is spent, shared across your agents | Wait for the window to roll over rather than retrying |
| Search says meaning search is unavailable | The instance is degraded | Search by exact words, and report the degradation instead of claiming nothing exists |

## Do not

- Probe by attempting writes until one succeeds. A refusal is information; a surprise write is a cost.
- Assume two instances are the same because they are both "Glassy".
- Report "nothing found" when the instance said its search was degraded.
- Assume the agent's name proves its identity; check whether it is pinned.
- Assume an agent's publish is direct because you hold the key.
- Put the instance's key or limits into a note, a prompt, or a chat that someone else reads.

## Agent prompt

If an agent runs this preflight for you, use [prompt.md](prompt.md). It must report the four answers before acting and stop at a limitation rather than work around it.

## Evidence

See [TESTED.md](TESTED.md). This card was written from the product's own documentation and is **source-reviewed but not run**: no manifest was read from a live instance, no refusal was observed, and no target user has tried it. It stays a draft, unlisted from the published index, until the preflight is exercised.
