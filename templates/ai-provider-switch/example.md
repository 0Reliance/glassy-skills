# AI provider switch: a filled example

Everything below is made up to show the structure in use. The agent names are labels, the apps are
described rather than named, and nothing here is a real account or key. Notice what is **not** in
it: no key, no password, and nothing from the letters or notes the agents work on.

---

## The plan

```markdown
# Switch plan

**Last drill:** 2026-10-04
**Glassys this covers:** our cloud

## Read this first
Everything an agent needs to do my work is in this Glassy: this plan and one hand-off brief per
job. No job depends on one AI company. To give a job to a different agent, follow part 3; to stop
the old one, follow part 4.

## 1. My agents

| Agent (key name) | Its job | App and AI today | Brief | Last drill |
|---|---|---|---|---|
| inbox-helper | Sorts new letters into the paperwork inbox and keeps its board current, twice a week | A chat app from AI company A | Hand-off brief: paperwork inbox | 2026-10-04 |
| reading-desk | Every Friday, a one-page summary of the articles I bookmarked that week | An open model I run myself, through Ollama | Hand-off brief: Friday reading summary | 2026-06-21 |
| writing-partner | Reads my drafts when I ask and leaves comments in a note beside them | A desktop app from AI company B | none yet | never |

## 2. Where each agent's instructions and memories live

| Agent (key name) | In Glassy | Outside Glassy (in its app's settings) | Copied into the brief? |
|---|---|---|---|
| inbox-helper | Brief; its own space: a memory of the board's id and which senders I file under "Home" | Custom instructions in the chat app: "short replies, never guess a date" | yes, 2026-10-04 |
| reading-desk | Brief; its own space: a memory of the summary layout I liked | A system prompt in the app I run the model with | yes, 2026-06-21 |
| writing-partner | Its own space: three memories about my style | A profile in the desktop app with two style rules, and a style guide file I gave it | not yet |

## 3. Giving a job to a new agent
(as in the template)

## 4. Turning off the old agent
(as in the template)

## Changes
- 2026-10-04: drill for the paperwork inbox; added two rules to its brief.
- 2026-08-30: writing-partner added.
- 2026-06-21: reading-desk moved from AI company A's app to an open model I run myself; old key
  turned off.
```

---

## A hand-off brief

```markdown
# Hand-off brief: paperwork inbox

**Agent doing it now:** inbox-helper
**Last checked:** 2026-10-04

## The job
Twice a week, turn each new letter I have photographed or typed into a row in the paperwork inbox,
with what it is, who sent it and the date anything is due, and rewrite the board.

## Read first
- The document "Paperwork inbox: how it works".
- Notes tagged `paperwork-inbox`, newest first, and only those.
- The board "Paperwork at a glance".

## What it may write, and where
- One note per letter, tagged `paperwork-inbox`, in my working space.
- The board "Paperwork at a glance", sent as a whole page each time.
- In its own space: one memory with the board's id. Nothing from the letters.

## Ask me first
- A calendar event for a due date: propose it, and add it only after my yes.
- Archiving a letter's note.
- When I am away: one question per pass, under Decisions on Today.

## How I like it done
- Short replies. Never guess a date: if a letter does not say, write "no date on it".
- Senders from the building's management company go under "Home".
- Amounts are left out of note titles and event titles.

## What a good result looks like
Every letter from this week has a note with its sender and due date (or "no date on it"), and the
board's "Due soon" list matches those dates.

## Things a new agent would not know
- Two letters from the same sender in one week are two notes, not one.
- I add photos on my phone in the evening, so a pass in the morning sees them all.
```

---

## The drill note

```markdown
# Switch drill

(the checklist from the template)

## Drill log
- 2026-10-04 · paperwork inbox · drill-oct (a chat app from AI company B) · had to ask about 2
  things: which senders go under "Home", and whether amounts go in titles · both added to the brief
  · drill key turned off.
- 2026-06-21 · Friday reading summary · reading-desk (an open model I run myself, through Ollama) ·
  found everything it needed · nothing added · kept: it does the job now, and AI company A's key
  was turned off.
```

---

## What the board shows for this example

On 2026-11-29: three agents. **Missing (4):** writing-partner has no brief, its instructions live
only in its app, and it has never had a drill; reading-desk's last drill was on 2026-06-21, so a
drill is due. inbox-helper's next drill is due by 2027-01-04.
