---
name: give-your-agent-a-desk
description: Give an AI agent its own name, its own space, and its own memory inside your Glassy, then confirm its work is recorded under that name. Use when setting up an agent for the first time, when agent work appears under your own name, or when you want an agent to resume a task instead of starting from nothing.
compatibility: Glassy cloud or self-host. Needs one named agent key and an agent product that can reach your Glassy. No group seats and no paid plan are needed for the base loop.
metadata:
  status: draft
  family: working-with-agents
  works_with: cloud,self-host
  requires: agent
  capabilities: agent-identity,agent-keys,notes,documents,search,recall,activity
  time_minutes: "20"
  risk: low
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# Give your agent a desk

**Promise** — "My agent writes as itself, keeps its working notes out of my way, and remembers where we left off."

**For** — You have just pointed an agent at your Glassy and everything it writes shows up as if you wrote it, or the agent starts every session from zero. If the open question is *how much* the agent may do rather than *who it is*, use the-trust-ladder instead. If you want standing rules for it, use house-rules-for-an-agent.

**Works with** — our cloud, your machine, or your own server. One named agent key per agent; an agent product that can read and write your Glassy over the documented agent connection. No seats, no paid plan, and no dispatch server are needed for the base loop. Cheapest base path: one key, one note, one memory.

**Where in Glassy** — Agent keys settings · Agents page · Notes · Documents · Search · the agent's own status and memory tools

## Choose your way

| If this is true now | Use this path |
|---|---|
| No agent is connected yet | Base loop below; steps 1 to 3 are yours, the agent starts at step 4 |
| The agent's work shows up under your name | Fix identity first — steps 1 to 3 — then re-check authorship |
| You want the agent to remember between sessions | Turn on recall at step 6 |
| You want to see what the agent keeps for itself | Agents page, own-space list; move anything into your workspace |
| Several agents will work for you | One key each; never share one key, and each keeps its own memory |
| Several people share this Glassy | Every person hands out their own keys; a key belongs to one person |

**Default:** the base loop. Ask only for missing information that changes which path is safe.

## Before you start

1. A Glassy you can sign in to, and an agent product already pointed at it.
2. One small piece of real work — a note you actually want written — as the test.
3. A permission check: read your instance's capability manifest for the named-key mode and the write lanes it offers. On the agent's side, check its status resource shows its name as verified.

## The loop

1. **Agent keys → create one key, named for the agent.** Give it a name you would recognise in a list of your own work. The key is shown once; it is never listed again. *Artifact: one named key.*
2. **Agent product → put the key in its configuration.** Keep the key out of notes, documents, and chat history. *Artifact: the agent can authenticate as itself.*
3. **Agent → ask it to confirm its identity.** Its status resource should show your key's name as verified. **Decision point:** if the name does not match, stop here and fix the key — two clients that declare the same name share one identity, and work written through a shared key is recorded as you. Everything later in this card depends on this line. *Artifact: one verified name.*
4. **Agent → have it write one short note** with a title you can scan, filed in your working space. *Artifact: one note.*
5. **You → verify by authorship, not by the success message.** Open the note, check the author says the agent's name, and use the search bar's author filter to find only that agent's work. *Artifact: one note you can find by its author.*
6. **Agent → have it store one thing worth knowing next time** (a preference, or where a project stands), then ask for it back in a later session. *Artifact: one memory that comes back.*
7. **Agents page → look at the three places.** Your working space, the archive, and the agent's own space. The own-space list shows what the agent keeps for itself; move anything you want to keep into your workspace. *Artifact: one visible, movable own-space list.*

## You end with

One named agent key · one note written by the agent and showing the agent as its author · one memory the agent recalled in a later session · one list of what the agent keeps in its own space, visible to you.

## Customize

- **The name** — the name you call the agent. Default: one short word you would say out loud.
- **Read-only or read-and-write** — default read-only for the first evaluation; grant write only for the note/memory run, then return to the access level you deliberately chose.
- **Where its drafts land** — your working space, the archive, or its own space. Default: its own space for working material, your working space for anything you asked for.
- **What it remembers** — default: preferences and where a project stands, not transcripts.
- **How it tells you** — default: a note plus one short notice. Text-first; it may read its own notes aloud if you prefer listening.
- **How many steps you take** — default: the whole loop in one pass. If you would rather do the identity check today and the rest tomorrow, say so; nothing about the outcome changes.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

The agent wrote one note that appears under its own name, remembered one fact and recalled it in a later session, and you can see and move what it keeps in its own space.

## Variants

- **Without an agent that can write** — steps 1 to 3 and 7 only; the rest happens by hand.
- **Several people on one Glassy** — each person owns their own keys; nobody sees another person's agent space.
- **Voice-first** — the agent may speak its brief; the artifacts stay text so they remain searchable.
- **Fewer steps** — do 1 to 5 today, 6 and 7 tomorrow.

## If it didn't work

- **What the user sees:** the note shows the person as author, or the agent says it cannot write.
- **What to do:** the key is not being used, or the agent is sharing an instance key. Create a named key, put it in the agent's configuration, start a fresh agent session, and re-check the status resource. Do not re-file the note by hand until the name verifies.
- **The memory does not come back.** Read it by its identifier rather than by search — a freshly stored memory may not be indexed yet. Say that it is a timing fact, not a lost memory.

## Do not

- Let two agents share one key; their work becomes indistinguishable.
- Accept "done" without opening the artifact.
- Let the agent write through your own sign-in; that is recorded as your work.
- Treat the agent's own space as secret — you can always see it and move it.
- Keep a key in a note, a document, or a shared chat.

## Agent prompt

If an agent performs any step of this card, use [prompt.md](prompt.md). It must verify the name before writing, read back every artifact, and report what it could not check.

## Evidence

See [TESTED.md](TESTED.md). Source-reviewed against the current product documentation and a live instance's capability manifest; no run has been performed. This card stays a draft until the loop is executed and observed.
