---
name: event-starts-an-agent
description: Attach an agent to a calendar event so the agent starts when the event starts, and read the run afterwards as a session with a receipt. Use when a meeting, appointment, deadline, or recurring slot should trigger work automatically instead of you remembering to ask. Not a card for running an agent right now by hand, and not for work that should fire on a due date rather than at a start time.
compatibility: Needs a self-hosted Glassy with the agent gateway and calendar automation enabled, plus one working agent dispatch connection. Hosted instances refuse local agent transports.
metadata:
  status: draft
  family: working-with-agents
  works_with: self-host
  requires: agent connection, calendar automation enabled
  capabilities: calendar,agents,notes
  time_minutes: "20"
  risk: medium
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# An event starts an agent

**Promise** — "The work starts itself when the time comes, and I can open the run afterwards and see exactly what it did."

**For** — someone whose work hangs off a fixed moment: a call you always need prepared, a shift that needs a handover, a deadline that needs a chase, a weekly review slot. If you want an agent to act when something comes *due* rather than when an event *starts*, use a rule-engine time trigger instead; if you want to ask an agent right now, start a session yourself.

**Works with** — your own Glassy server. Event-triggered dispatch is a self-host capability with three prerequisites, all of them yours to set: the instance's agent gateway flag on (`ENABLE_AGENT_GATEWAY=true`), its calendar automation flag on (`ENABLE_CALENDAR_AUTOMATION=true`), and one dispatch connection whose transport answers. Every automation flag defaults to off, so an untouched instance skips the dispatch silently rather than failing loudly. A hosted instance refuses the local agent transports outright, so there is no cloud-only path to this card.

**Where in Glassy** — Calendar (the event editor) · Settings → Connections → Connect your AI → Agent dispatch · Agents (the session timeline) · the activity feed

## Choose your way

| If this is true now | Use this path |
|---|---|
| A dispatch connection already exists and answers a test turn | Base loop below: attach the task to the event |
| No connection yet, or the last one failed | Build and test a connection first, then return to the event |
| You are on a hosted instance | This card's calendar-triggered local dispatch is not available there; use a self-hosted Glassy for this workflow |
| The run may need to ask you something mid-way | Use a transport that can raise an approval request; the others cannot |
| You want the agent to act when a task comes due, not when an event starts | Rule-engine time triggers (on due, on overdue) with the same connection |
| You only want to know whether it would work | Run the same prompt by hand in a session before you attach it to anything |

**Default:** the base loop. Ask only about missing information that changes which path is safe or possible.

## Before you start

1. **The concrete prerequisite:** a dispatch connection that answers. Prove it by hand — start a session, send one turn, get one reply back. A connection that cannot do that will not do it on a tick either.
2. **The harness choice, made once.** The connection form offers only the transports and placements that belong to the harness you picked, and the instance publishes the same catalog it will accept. Subprocess transports (a headless CLI, a local JSON-RPC runtime) belong on a machine you control and are refused on a hosted instance; a hosted agent API needs a provider key and carries its own privacy terms. Choose for where the work and the tool output should live.
3. **The starting material:** one calendar event that really starts at a known time, and the task text you want run when it does.
4. **The permission and capability check:** which transport the connection uses, whether that transport can raise an approval request, and what the run is allowed to write, publish, or ask.

## The loop

1. **Settings → Connections → Connect your AI → Agent dispatch → add the target.** Choose the harness first; the form then offers only that harness's transports and placements. Fill in what the transport needs, save, and leave it reachable from the instance — not only from the machine you are sitting at.
2. **Test the connection by hand.** Start a session and send one turn. Read the reply. A connection that cannot answer now will fail silently later. *Artifact: one session with a reply.*
3. **Calendar → open the event you care about and find "When this event starts, run an agent".** The task lives on the event, so it travels with the event to whichever device opens it.
4. **Write the task as one instruction with one output.** Say what to read and what to produce. The agent receives your task text, not the event's own description, so anything it needs must be in the task. *Artifact: the event carrying the task.*
5. **Decision point — what the run may touch.** Reading is not writing. Writing is not publishing. Publishing is not asking the owner. Give the run the smallest of those it needs; a run that only reads cannot cause the damage a run that publishes can.
6. **Let the tick do it.** Dispatch happens on a minute tick, so the run starts at the event's start minute, not instantly. A restart does not re-fire an occurrence that already ran.
7. **Verify by reading the receipt, not the tick.** A successful dispatch leaves a session with its own event list, visible in the Agents timeline and in the activity feed. One occurrence of the event produces one attempt, recorded so a restart cannot double-fire it. *Artifact: a session you can open.*
8. **Read what the run did.** The session's events show the turn starting and finishing, the tools it called, any approval it asked for, and any error. The successful start of a session is not the successful completion of the work.
9. **Close the loop.** If the run produced something for you, open it and use it. If it errored, the error event names why, and you fix the cause before the next occurrence rather than waiting for another failure.

## You end with

The dispatch connection entry · the event carrying the agent task · the session and its event list · the activity feed entry · the once-per-occurrence dispatch record · whatever the run produced, in the place you told it to put it.

## Customize

- **Where the output lands** — the agent's own space (out of your everyday views, still visible and movable by you) or the shared space you read every day. Default: shared, so the result is somewhere you will actually find.
- **The shape of the task** — one instruction and one output is the shortest thing that works. Longer prompts are harder to verify and easier to get wrong quietly.
- **When the run happens** — an event start, or a rule-engine trigger on something that comes due. Same connection, same receipt, different trigger.
- **What it may do** — read only, read and write, write and publish, or stop and ask. Each step wider is a step you are not reading.
- **How often it runs** — a recurring event fires once per occurrence. Attach to one event first; do not attach to a whole series before you have seen a single run succeed.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

One occurrence of the event produced a session you can open, whose event list shows the turn finished, and whose output is the artifact you asked for — or whose error names the cause you then fixed.

## Variants

- **With a recurring event** — each occurrence is its own dispatch and its own receipt. Watch the first occurrence, not the fifth.
- **With a transport that cannot ask permission** — the run cannot stop and ask. Write the task so it needs no answer, and read the receipt each time instead.
- **With a rule-engine trigger instead** — same connection, same receipt; the trigger is "this came due" rather than "this began".
- **For a team** — each person attaches their own task to their own event on their own instance. Do not share one account to share a dispatch.

## Accessibility

- The task text is plain prose and the receipt is a list of events; both read in order with a screen reader and need no color, pointer precision, or animation.
- One task, one output keeps the receipt short enough to skim by eye — long multi-part tasks produce long multi-part receipts that people stop reading.
- Nothing in the loop depends on remembering an earlier screen: the event editor shows the attached task, and the Agents timeline shows the run.
- If you would rather not read events, ask the run to leave a one-line summary in its output and treat the event list as the detail you open only when the line surprises you.
- Offer a text-only path: the same run, reported as a note you can read, instead of an in-app panel.

## If it didn't work

- **Nothing happened at the event's start time.** The instance's agent gateway or calendar automation is off, the connection is unreachable from the instance, or the task is attached to a different event than the one you watched. Check the instance's automation settings, then start a session by hand: if that fails too, the connection is the problem, not the event.
- **A session appears but stays empty.** The transport opened a session but no turn completed. Read the session's error event and the connection's own error output.
- **The run stops and waits.** Some transports can raise an approval request and the run waits for your answer; others cannot raise one at all. If nothing ever asks, the transport cannot ask.
- **It ran twice.** One occurrence is one attempt, recorded so a restart cannot replay it. A second run usually means the task is attached to two events, or the event's time was moved and both times counted.
- **It ran and produced nothing useful.** The task did not say what to read. The agent does not receive your event description, only your task text.

## Do not

- Attach a task to an event in a calendar that other people can edit without knowing it.
- Give a run write or publish rights it does not need to do its job.
- Read "the session started" as "the work happened".
- Put credentials, personal secrets, or anything you would not publish in the task text; it is stored with the event.
- Attach the same task to a long series before one occurrence has succeeded.

## Agent prompt

If an agent helps you set this up, attach the task, or read the receipt, use [prompt.md](prompt.md). It must not enable instance automation, publish, or widen the run's permissions without your separate yes.

## Evidence

See [TESTED.md](TESTED.md). This card was written from the product's own documentation and is **source-reviewed but not run**: no dispatch was executed, no receipt was observed, and no target user has tried it. It stays a draft, unlisted from the published index, until the loop is exercised end to end.
