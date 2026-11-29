---
name: capture-without-sorting
description: Capture notes, pages, and voice memos without filing them, then find them again by description. Use when saving scattered thoughts and references for later.
compatibility: Glassy cloud or self-host; no agent or AI required. Glassy Capture and Voice Studio are optional; typing is a complete alternative to speech.
metadata:
  status: draft
  family: personal-knowledge
  works_with: cloud,self-host
  requires: none
  capabilities: notes,capture,voice,search
  time_minutes: "10"
  risk: low
  owner: claude-pm2
  reviewer: Hermes-pozicontrol
  last_verified: "2026-11-11"
---

# Capture without sorting

**Promise** — "Everything I save lands somewhere I can find it again, and I never file a thing."

**For** — someone who saves links, thoughts, and voice memos in five places and can find none of them a week later. If you need to reorganize an existing library rather than capture new material, use a knowledge-gardening card instead.

**Works with** — our cloud, your machine, or your own server. No agent is needed. No AI is needed for the base loop; meaning search needs an available search model, and the card includes a word-search fallback.

**Where in Glassy** — Notes · Glassy Capture · Voice Studio · Search

## Choose your way

| If this is true now | Use this path |
|---|---|
| You want to capture directly | Base loop below |
| You cannot or do not want to speak, have no microphone, or share a quiet space | Type the thought as a note; the outcome is the same |
| You do not have Glassy Capture | Paste the page link and your reason into a note |
| An agent is capturing for you | Give it [prompt.md](prompt.md); require the reason line and read-back |
| The page is already saved | Open the existing save and add/update your note instead of creating another |

**Default:** capture directly with the tools you already have. Do not require speech, an extension, or an agent.

## Before you start

1. A Glassy you can sign in to.
2. One thought and one page you genuinely want to keep.
3. Optional: Glassy Capture for a page and Voice Studio for speech. Typing works for both.

## The loop

1. **Notes → write one thought as a note.** Give it a title — a few words is enough. Do not choose a place for it. *Artifact: one note.*
2. **Glassy Capture → save one page you would normally leave open in a tab.** Open **Add personal note** and write one line about why you saved it. That line is what you will search for. *Artifact: one saved page with a reason attached.*
3. **Voice Studio → say one thing out loud, or type it as another note.** Thirty seconds is plenty. Review the title and transcript; the app can supply a title for you. *Artifact: one voice note or text note with readable words.*
4. **Add one tag to each, from a list of three you pick now and never grow.** Suggested: `read`, `do`, `keep`. A tag you have to think about is filing by another name. *Artifact: three tagged items.*
5. **Search → later, find each of the three.** Describe the note and voice note the way you would to a friend; find the page by the line you wrote. If Glassy says meaning search is unavailable, search the exact words you wrote or the tag instead; that is degraded search, not proof that nothing exists. *Artifact: three found items.*
6. **Once a week, open `read` and `do`,** and move one thing from each list into the week you are actually living. `keep` is allowed to sit still.

## You end with

One note · one page with a reason · one voice or text note · three tags · three items you found again without relying only on their titles.

## Customize

- **The three tags** — `read` / `do` / `keep` work; pick words you would say out loud.
- **The weekly pass** — same day each week; ten minutes.
- **With an agent** — ask it to open `read` and `do`, list what is present with its dates, and ask which items still matter. It reports; you decide.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

You found all three items by description or by the stated word-search fallback, and one thing moved from `read` or `do` into your actual week.

## Variants

- **Without speech** — type the thought. Do not create a voice recording merely to satisfy the card.
- **Without the extension** — save a note containing the link and your reason line.
- **With an agent** — the agent captures and reads back the artifacts; you choose the reason, tags, and what enters your week.

## If it didn't work

- **You could not find the page you saved.** Add your reason in the personal-note field, then search that line. If meaning is unavailable, use its exact words or your tag.
- **The capture says "Already saved".** Open the existing page and add or update your note; do not create a duplicate.
- **Everything is in `keep`.** `keep` is a shelf, not a decision. Move one item to `read` or `do`.

## Do not

- Build a folder tree. The tags are the whole system.
- Tag for a project you might start. Three tags, four at most.
- Let the weekly pass become a reading assignment.
- Treat "no meaning results" as "nothing exists" when Glassy reports degraded search.

## Agent prompt

If an agent captures or reviews material for you, use [prompt.md](prompt.md). It must preserve your reason line, verify the saved artifacts, and ask before deletion or publication.

## Evidence

See [TESTED.md](TESTED.md). The earlier agent-only capture run is historical and does not validate the extension path or the non-speaking route. This card remains a draft until those paths and the weekly review are run independently.
