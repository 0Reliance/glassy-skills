# Scoped AI boundary map

One clear map showing which folders an AI helper is allowed to read, which walls physically block
it, and how the whole setup still works when you switch AI off completely.

![The "Scoped AI boundary map" board, filled with made-up example data](../../assets/templates/scoped-ai-boundary.webp)

*The board, with made-up example data. [On a phone](../../assets/templates/scoped-ai-boundary-phone.webp).*

**For:** a household, attorney, or small business wants help from an AI assistant inside part of
their workspace — without letting that helper read private family paperwork, client matters, or
other groups' folders.

**You end with:**
- A short permission note, **AI access rules**, tagged `scoped-ai-boundary`, listing each helper,
  which groups it may touch, and what stays locked.
- An interactive board, **Scoped AI boundary map**, tagged `scoped-ai-boundary-board`, drawing all
  six spaces of a Glassy workspace as a circuit map with an **Agency helper / Family helper / AI
  off** switch that lights allowed paths and trips circuit breakers on blocked walls.

## What is inside

| File | What it is |
|---|---|
| [TEMPLATE.md](TEMPLATE.md) | The written permission checklist for every helper and group |
| [example.md](example.md) | A made-up agency + family setup comparing two scoped helpers and AI off |
| [board.html](board.html) | One self-contained responsive HTML board with a 6-space circuit SVG |
| [prompt.md](prompt.md) | What to give your agent to audit and record its own boundary |
| [TESTED.md](TESTED.md) | What was run in browser checks and what has not been run yet |

## Private by default

Never grant an AI helper full-account admin rights when a single group is enough. Private legal
notes, medical records, passwords, ID numbers, and banking details stay outside every helper's
group unless a human explicitly exports one redacted summary for a single task.

## Works with

Both Glassy Cloud and a self-hosted Glassy. Giving each AI helper its own scoped group permissions
so other groups are blocked at the server requires a self-hosted Glassy with People and agent keys
enabled. On a cloud account, keep private items out of connected notes or pause agent keys when
handling sensitive matters.

## Without AI

Switch the board to **AI off**. Every other template in this library — notes, schedules, boards,
checklists, and votes — works entirely by hand with no AI key connected.

## After a week

Anyone in the household or company can point to the exact wall separating work, family, and
private vault notes, and can shut off an AI helper in seconds.
