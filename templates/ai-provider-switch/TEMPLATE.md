# AI provider switch: the structure

Three parts: one plan document, one hand-off brief per job, and one note for the quarterly drill.
Copy each part as it is and answer the questions in place of the prompts. Leave a cell empty rather
than guessing: an empty cell shows up as a gap you can fill later.

Never write a key, password, ID number, or full card or account number anywhere in it; for a
reference that works like an account number, keep the last four digits at most. Write a key's name,
never the key.

---

## Part 1: the plan

**Title:** Switch plan
**Tag:** `ai-provider-switch`

```markdown
# Switch plan

**Last drill:** <date>
**Glassys this covers:** our cloud / a Glassy I run / both, kept in sync

## Read this first
Everything an agent needs to do my work is in this Glassy: this plan and one hand-off brief per
job. No job depends on one AI company. To give a job to a different agent, follow part 3; to stop
the old one, follow part 4.

## 1. My agents
<!-- One row per agent you use. "Key name" is the name you gave its key in Glassy.
     "App and AI today": the app it runs in and the AI it uses, in your own words,
     e.g. "a chat app from one AI company", "an open model I run myself, through Ollama".
     "Last drill": the date a different agent last did this job from the brief alone. -->

| Agent (key name) | Its job | App and AI today | Brief | Last drill |
|---|---|---|---|---|
| | | | Hand-off brief: <job> / none yet | YYYY-MM-DD / never |

## 2. Where each agent's instructions and memories live
<!-- In Glassy: the job's hand-off brief, and the agent's own space (its memories and working
     notes; Settings → Agent access (MCP) lists each agent's own space).
     Outside Glassy: whatever the agent's app holds in its own settings (instructions, a profile,
     files you gave it, its own memory). Anything that exists only outside Glassy goes with that
     app if you leave it.
     "Copied into the brief?": yes, with the date, once the brief holds everything that matters. -->

| Agent (key name) | In Glassy | Outside Glassy (in its app's settings) | Copied into the brief? |
|---|---|---|---|
| | Brief; its own space: <what it keeps there> | <what the app holds> | yes, YYYY-MM-DD / not yet |

## 3. Giving a job to a new agent
1. Choose the new agent: another company's app, an open model you run yourself, or any agent that
   connects to Glassy. It needs to connect to Glassy; nothing here needs a paid AI plan.
2. In Glassy, where you make agent keys, make a new key named for the new agent. A key is shown
   once: put it straight into the new agent's app and do not write it down here.
   With two Glassys in sync, make a key on each Glassy it will use, with the same name on both.
3. Give the new agent its first message: "Read the document Switch plan and the document
   Hand-off brief: <job> in my Glassy, then tell me in your own words what the job is, what you
   will read, what you will write and what you will ask me first."
4. Check its answer against the brief. Then give it one small piece of the job and read what it
   wrote.
5. Change the agents table in part 1: the new key name and the app and AI it uses.

## 4. Turning off the old agent
1. First, look at the old agent's own space in Glassy (Settings → Agent access (MCP)). Anything in
   it that the job needs and the brief does not yet say: add it to the brief.
2. In Glassy, where you made the old agent's key, turn that key off. With two Glassys in sync,
   turn it off on each.
3. In the old agent's app, remove the connection to your Glassy, if the app has one.
4. Add a dated line below under "Changes".

## Changes
<!-- One dated line each time an agent is added, switched or turned off. -->
```

---

## Part 2: a hand-off brief (one per job)

**Title:** Hand-off brief: \<job\>
**Tag:** `ai-provider-switch`

Write it so that an agent that has never seen your Glassy, from any company, can do the job from
this page and what it names.

```markdown
# Hand-off brief: <job>

**Agent doing it now:** <key name>
**Last checked:** <date>

## The job
<!-- One or two sentences: what the agent does, how often, and for what. -->

## Read first
<!-- The notes, documents, boards and tags the agent needs, by title or tag, in the order to read
     them. Nothing else of mine. -->
-

## What it may write, and where
<!-- What it makes or changes, with titles and tags, and where it goes: my working space (so I see
     it) or its own space (for its own working notes). -->
-

## Ask me first
<!-- Anything shared, published, deleted, put on the calendar, or about another person. When I am
     here, ask in the chat; when I am away, one question per pass under Decisions on Today. -->
-

## How I like it done
<!-- Copied from the agent's instructions in its own app and from what it keeps in its own space:
     the wording, the format, what to leave out. Only what this job needs. -->
-

## What a good result looks like
<!-- One concrete check: what exists in my Glassy afterwards, and how I would know it is right. -->

## Things a new agent would not know
<!-- Habits, exceptions and decisions the current agent learned along the way. A new agent cannot
     read another agent's memories, so anything that matters goes here. -->
-
```

---

## Part 3: the drill note

**Title:** Switch drill
**Tag:** `ai-provider-switch`

```markdown
# Switch drill

Once a quarter, about an hour. A second agent does one small job from Glassy alone.

## Before
- [ ] Choose one small job from the agents table, and a second agent that uses a different app
      or a different AI from the one doing it now.
- [ ] Make a key for the drill agent, named for it, where you make agent keys in Glassy.
      On a free cloud account you can hold two keys at a time: make room first if you need to.
- [ ] Choose one small piece of the job, one the brief says how to check.

## During
- [ ] Give the drill agent only the first message in part 3 of the plan, then the small piece.
- [ ] Do not explain anything the brief does not say. Note each question it has to ask you.

## After
- [ ] Read what it wrote, against "What a good result looks like" in the brief.
- [ ] Add to the brief everything it had to ask you, and anything it got wrong because the brief
      did not say.
- [ ] Turn the drill key off, unless you are keeping the new agent for the job.
- [ ] Change "Last drill" for that agent in the plan, and add a line to the drill log.

## Drill log
<!-- One line per drill: date · job · drill agent (key name) and its app and AI · found everything
     it needed / had to ask about <n> things · what you added to the brief · drill key turned off
     or kept. -->
```

---

## Part 4: the board

The board **Agents and drills** is [board.html](board.html): one page your agent fills from the
plan and the drill log. It shows each agent by key name, its job, its app and AI in a few words,
whether its job has a brief, whether its instructions are all in Glassy, and the date of its last
drill. Tag it `ai-provider-switch-board` so it never appears among the plan's notes.
