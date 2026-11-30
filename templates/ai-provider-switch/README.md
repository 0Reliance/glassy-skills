# AI provider switch

Proof that your context is yours. One document in your Glassy lists the agents you use, what each
one does, where its instructions and memories live, and how to give its job to a different agent:
another company's app, an open model you run yourself (through Ollama, for example), or any other
agent that connects to Glassy. Each job has a hand-off brief, written from what is in your Glassy,
that a new agent reads first. Once a quarter a short drill proves it: a second agent does one small
job from Glassy alone, and you write down how it went. A board shows each agent, its job and the
date of its last drill.

![The "Agents and drills" board, filled with made-up example data](../../assets/templates/ai-provider-switch.webp)

*The board, with made-up example data. [On a phone](../../assets/templates/ai-provider-switch-phone.webp).*

Part of the templates on Glassy Learn: [learn.glassy.fyi/templates](https://learn.glassy.fyi/templates).

**For:** you want to know you could move your work to a different AI agent in an afternoon, whether
your AI company goes down, raises its prices, or you simply want to change.

**You end with:**
- A document, **Switch plan**, with four parts: your agents and what each one does; where each
  agent's instructions and memories live, in Glassy and outside it; how to give a job to a new
  agent with its own key; and how to turn the old agent's key off.
- One document per job, **Hand-off brief: [job]**, that a new agent reads first: what the job
  is, what to read in your Glassy, what to write and where, what to ask you first, and what a good
  result looks like.
- A note, **Switch drill**, with the quarterly check and a dated line for each drill.
- A board, **Agents and drills**, showing each agent, its job, the date of its last drill and what
  is missing: a job with no brief, instructions that live only in one app, a drill that is due.

## What is inside

| File | What it is |
|---|---|
| [TEMPLATE.md](TEMPLATE.md) | The plan, the hand-off brief and the drill note, with every heading and the question under it |
| [example.md](example.md) | The same structure filled with made-up agents and jobs |
| [board.html](board.html) | The board: one page that shows each agent and its last drill, with nothing in it until you fill the plan |
| [prompt.md](prompt.md) | What to give your agent so it sets this up, writes the briefs with you, and what to give a second agent for the drill |
| [TESTED.md](TESTED.md) | What has and has not been tried |

## How it works

1. **List your agents.** For each one: the name you gave its key in Glassy, its job in a sentence,
   and the app and AI it uses today.
2. **Bring the instructions home.** Whatever an agent was told in its own app's settings
   (instructions, a profile, files it was given) is held by that app, not by you. Copy what matters
   into the job's hand-off brief in Glassy, so it does not depend on that app.
3. **Write a brief per job.** Ask the agent doing the job today to draft it with you from what it
   keeps in Glassy, including its own memories; you read it and keep what is right. A new agent
   cannot read another agent's memories, so anything that matters has to be in the brief.
4. **Once a quarter, run the drill.** Make a key for a second agent (a different app or a different
   AI), give it the brief for one small job, and let it work from Glassy alone. Write down what it
   found, what it could not find and how long it took, fix the brief, then turn the drill key off.
   About an hour.

To switch for real, do the same as the drill with the job you are moving, then turn the old key off.

## Private by default

The plan says which agents you use and which apps hold their instructions; the briefs say what
each agent is allowed to read and do. Everything stays in your own working space: on a Glassy with
several people, nobody else sees the plan, the briefs, the drill note or the board unless you share
them.

- A key is never written here. A key is shown once, when you make it, and goes straight into the
  agent's app; the plan says only the key's name.
- Briefs describe the job, not your private life. "Sort new letters into the paperwork inbox" is
  enough; the letters themselves stay where they are.
- An agent's own memories can hold things you told it in passing. When it copies from them into a
  brief, read what it wrote before you keep it.
- A drill agent gets only the brief for its one job and reads only what that brief names.

Never put passwords, ID numbers, or full card or account numbers in it; for a reference that works
like an account number, keep the last four digits at most.

## Works with

Our cloud and a Glassy you run, the same way. Nothing in this template needs a Glassy you run.

- **Keys.** A free cloud account holds at most two agent keys. If you already use two agents, make
  room before the drill, or run the drill on a Glassy you run. Glassy shows your keys where you
  make them.
- **Two Glassys in sync.** The plan, the briefs, the drill note and the board travel with sync;
  keys do not. Give the new agent a key on each Glassy it will use, with the same name on both, and
  turn the old key off on each. Let one Glassy keep the board up to date.
- **Any agent.** No step depends on one AI company, and nothing here needs a paid AI plan: an open
  model you run yourself is a fine second agent. Glassy does not supply the AI on a Glassy you run;
  the AI comes from the agent you connect. How each kind of app connects:
  https://docs.glassy.fyi/02-core-features/integrations/mcp-server/

## Without AI

1. Make a new document called **Switch plan** and paste in the plan part of
   [TEMPLATE.md](TEMPLATE.md). Fill in the agents table first.
2. For each job, make a document called **Hand-off brief: [job]** and paste in the brief part.
   Copy into it what you told the agent in its app's settings, and what you can see the agent keeps
   in its own space in Glassy (Settings → Agent access (MCP) lists each agent's own space).
3. Make a note called **Switch drill**, paste in the drill part, and tag the plan, the briefs and
   the note `ai-provider-switch`.
4. Put the next drill date in your calendar yourself, three months from today.

The board is the one part that needs an agent or a pasted page. Without it, the agents table in
the plan has a "Last drill" column: an empty cell, or a date more than three months back, means a
drill is due.

## After a week

The plan lists every agent you use with its job, at least one job has a hand-off brief that holds
everything its instructions said in the agent's own app, and the drill date is in your calendar.
