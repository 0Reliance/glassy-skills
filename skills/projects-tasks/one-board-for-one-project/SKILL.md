---
name: one-board-for-one-project
description: Build one linked project board over real notes, checklists, and decisions. Use when a project is scattered and you want one current picture.
compatibility: Glassy capabilities and prerequisites are stated in this card; check the running instance before acting.
metadata:
  status: draft
  family: projects-tasks
  works_with: cloud,self-host
  requires: agent
  capabilities: notes,checklists,canvas,decisions,search
  time_minutes: "25"
  risk: medium
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---
# One board for one project

## Promise
I can open one page and see what my project needs next.

## For
A person with one active project whose actions, notes, and decisions live in separate places. If you only need a weekly plan, use plan-your-week instead.

## Works with
Self-host or cloud with an agent that may create notes and a canvas. A no-agent route produces a linked project text note, not a canvas.

## Where in Glassy
Notes · Documents · Decisions · Canvas · Search

## Choose your way
| Situation | Route |
|---|---|
| Agent can write notes and canvas | Build the full board |
| No agent or no canvas capability | Build the project text note and keep the board as a later variant |
| Existing project material | Search and link it before creating anything |
| New project | Create three fresh backing notes with no invented status |

**Default:** use the shortest safe route that produces the promised artifact. Ask only for missing context that changes feasibility, safety, or route; do not infer user types.

## Before you start
1. One real project and a named outcome.
2. An agent with note/canvas write access for the full route.
3. Three starting sources: actions, current note, and open decision or question.

## The loop
1. **Search → gather existing project material.** Read the hits; do not build from titles alone.
2. **Notes → create or update the backing notes.** Use a checklist for actions, text for current state, and a linked decision when a choice exists.
3. **Agent → create a canvas board over those exact notes.** Compute any counts from the backing items; every card links to its source.
4. **Read back → verify the canvas type, source links, and values.** Open the board and one linked source.
5. **Review → ask the owner what changed or what is missing.** Record the answer as a note or decision outcome.
6. **Close → leave the board and source links.** Mark any unverified refresh behavior explicitly.

## You end with
Backing notes/checklist · one linked canvas or text fallback · one verification note · an explicit next-action list.

## Customize
- Choose the project name, three useful sections, and review cadence.
- Keep only metrics derived from real backing items.
- Start with three sources; add sections only when they answer a new question.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when
The board or fallback note opens, every displayed claim traces to a backing item, and the owner can name the next action.

## Variants
- **Solo:** the owner reviews the board.
- **Group:** share backing items deliberately before sharing the board.
- **Text-only:** use a structured text note with the same sections and links.

## If it didn't work
- **A board value has no source:** remove it or create the real backing item first.
- **A link fails:** repair the stored source identity; do not publish a decorative card.
- **Canvas is unavailable:** complete the text fallback and say what is missing.

## Do not
- Do not invent numbers for a demo.
- Do not overwrite an existing project note because a lookup failed; stop and identify it.
- Do not publish the board without a separate yes.

## Agent prompt
When an agent participates, use [prompt.md](prompt.md). It must preserve the owner's choices, verify artifacts, respect approval boundaries, and clean up test items.

## Evidence
See [TESTED.md](TESTED.md). This is a source-reviewed draft, not a demonstrated outcome.
