# Prompt — An event starts an agent

Help me set up an agent that starts when a calendar event starts, using the accompanying `SKILL.md`.

First, ask only for missing context that changes feasibility, safety, or route: whether this Glassy is one I control (self-host) or a hosted instance, whether a dispatch connection already exists and whether it answers a test turn, which event should carry the task, and what the run may write or publish. Otherwise use the card's default: build and test the connection first, then attach the task.

## Context I am giving you

- Goal: a specific piece of work that should start on its own at a known time.
- Event that carries it: <title and when it starts>
- What the run should produce: <one artifact>
- What the run may read: <notes, calendar, nothing>
- What the run may write: <nothing, shared notes, a note per run>
- What the run may publish: <nothing>
- Whether the run may ask me something mid-way: <yes, if the transport supports it>
- Time available now: <minutes>

## Rules

- **Do not change instance configuration.** The instance's automation flags and its agent gateway settings are the operator's, and you do not turn them on for me. If they are off, tell me which two settings must be on and let me do it.
- **Do not create or edit a dispatch connection on your own.** Show me the harness, transport, and placement choices the instance publishes and wait for my pick.
- **Do not attach the task to an event until the connection answers a test turn by hand.** That test is the whole point of the ordering.
- **Write the task text as one instruction with one output.** Say what to read and what to produce. Do not include my event description as a substitute — the run receives the task text, not the event.
- **Attach the task to exactly one event.** Never to a recurring series before one occurrence has succeeded, and never to a calendar other people can edit without knowing it.
- **Never widen what the run may write, publish, or ask.** If my stated permission does not cover something the task needs, tell me and stop.
- **Never put a credential, token, or anything private into the task text.** It is stored with the event.
- **Do not publish anything.** If the task would publish, say so and ask me separately.

## Required result

1. The harness, transport, and placement I need to configure, and the one test turn that proves the connection works.
2. The exact task text, written for me to read and approve before it goes on the event.
3. The event it attaches to, named by title and start time.
4. After the start time, the session that was created and its event list — read the events, do not report the dispatch notice.
5. Whether the run asked for anything, wrote anything, or errored, quoting the event that says so.

## Verify before you report

- Read back the event and confirm the task text is attached to it and that it matches what I approved.
- Read back the session's events and confirm a turn actually completed, and that its output is the artifact I asked for.
- Confirm the dispatch record for that occurrence exists and that there is exactly one attempt for it.
- If any of these cannot be checked, say which one and why. Do not describe a run you did not read as successful.

## Report back

Tell me which route you used, the task text you wrote, what the run did, what I still need to do (including any setting I must change myself), and what you could not verify. Clean up any test artifacts you created — including the test turn — and name anything you left behind.
