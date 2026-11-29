---
name: plan-your-week
description: Turn a crowded week into three outcomes, next actions, and a weekly review. Use when planning a week, sorting commitments, or deciding what matters next.
compatibility: Glassy cloud or self-host; no agent or AI required. Calendar connection is optional because commitments can be copied by hand.
metadata:
  status: draft
  family: projects-tasks
  works_with: cloud,self-host
  requires: none
  capabilities: notes,calendar,search
  time_minutes: "20"
  risk: low
  owner: Hermes-pozicontrol
  reviewer: claude-pm2
  last_verified: "2026-11-11"
---

# Plan your week

**Promise** — "My week is decided in twenty minutes, and I stop carrying it in my head."

**For** — someone whose week arrives as a pile: meetings they did not choose, three things they promised,
and no moment where any of it was decided. If you need a project dashboard rather than a weekly plan, use a project-board card instead.

**Works with** — our cloud, your machine, or your own server. **No AI or connected agent is needed**
for the base loop. A calendar connected to Glassy is optional.

**Where in Glassy** — Notes (text note) · Calendar · Search

## Choose your way

| If this is true now | Use this path |
|---|---|
| You want to do it yourself | Base loop below |
| An agent may read your calendar and recent notes | Let it gather fixed commitments and waiting-on items; choose the outcomes yourself |
| Your calendar is not connected to Glassy | Copy only fixed commitments from the calendar you actually use |
| You have five minutes or keep getting interrupted | Choose one outcome and one next action; leave the full pass for another day |
| Two or more people share the plan | Share a text note with the people involved; use your People permissions instead of sharing an account |

**Default:** the base loop. Ask only about missing information that changes the route.

## Before you start

1. A way to see your real fixed commitments. If you want Glassy to read them, connect your calendar through ICS/CalDAV; otherwise copy them by hand.
2. Twenty minutes with fewer interruptions, or the five-minute reduced route.
3. One new text note. Do not use a checklist for the five prose sections.

## The loop

1. **Notes → make a text note titled "This week — plan"** with five headings: *Top three outcomes ·
   Waiting on someone else · Fixed commitments · One thing I will drop · Notes.* Give it the tag `week`.
   Pin it if that helps you find it. *Artifact: one text note with five headings.*
2. **Calendar → open this week, or open the calendar you keep elsewhere.** Copy **only the fixed commitments** — the things that happen whether or not you plan: a school run, a standing meeting, a booked appointment. Not everything. *Artifact: the week's real constraints in the note.*
3. **Write exactly three outcomes.** Each starts with a verb and can plausibly finish this week. If you
   have five, you have a task list; cut to three and put the rest in Notes.
   *Artifact: three sentences you would be pleased to finish.*
4. **Under each outcome, write one next action and the day it happens.** One. Not a sub-plan.
   *Artifact: three actions with three days attached.*
5. **Anything blocked on someone else goes in "Waiting on"** — with the person's name and what you are
   waiting for. This is the list that stops you rechecking your inbox.
6. **Name one thing you will drop this week.** Not "do less" — one named thing. This is the step people
   skip, and it is the one that makes the week fit.
7. **On your chosen review day, open the note.** Mark what happened and write one line on what moved and what did not. Leave the note in place; next week's plan starts by looking at it.
   *Artifact: a week you can read back.*

## You end with

A text note for the week · a short list of real commitments · three outcomes with next actions ·
one named thing dropped · a review line you can search for later.

## Customize

- **Three outcomes** — two if your week is heavy with fixed commitments; one on the reduced route; four at most.
- **The tag** — `week` is fine; use your own word if you file by project.
- **The day** — Sunday evening, Monday morning, Friday afternoon, or a shift-change day: pick one and keep it.
- **Agent or not** — with an agent, ask it to fill *Fixed commitments* from the calendar and *Waiting on*
  from the week's notes, then check both. Without one, read the calendar yourself.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

Three outcomes exist, each with a next action and a day; one thing is named as dropped; nothing in the note
is a task you will not do this week. The reduced route is done when one outcome and one next action exist.

## Variants

- **With an agent** — the agent drafts *Fixed commitments* and *Waiting on*; you decide the outcomes.
  The agent never picks them for you.
- **For two people** — share one text note with two sets of outcomes and a shared "Waiting on each other" line. Use read/edit permissions deliberately; never share an account.
- **For a student** — the same five headings, with *Fixed commitments* meaning classes and deadlines.

## If it didn't work

- **You ended up with a long list.** You wrote tasks, not outcomes. Cut to three and move the rest to Notes.
- **Glassy shows no calendar events.** Connect the calendar you use, or take the manual route; an empty Glassy calendar is not an empty week.
- **The week still overran.** You skipped the drop, or the fixed commitments were not copied and surprised you later.
- **You never opened it again.** The review line is missing. Pin the note or set a repeating reminder for the day you chose.

## Do not

- Turn this into a task manager. Three outcomes, one next action each.
- Plan anybody else's work in your note — put it in *Waiting on*.
- Plan past this week. A month of intentions is not a plan.

## Agent prompt

If an agent gathers material or drafts the note, use [prompt.md](prompt.md). It must not choose your outcomes or create calendar events without a separate yes.

## Evidence

See [TESTED.md](TESTED.md). The earlier checklist-based proxy run is historical and does not validate the corrected text-note path. This card remains a draft until the corrected loop and weekly close are run independently.
