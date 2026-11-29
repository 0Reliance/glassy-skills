---
name: clear-the-desk
description: Clear a cluttered Glassy workspace by giving every note, document, and saved link one disposition — keep, file away, or delete — and a written record of what you decided. Use when the workspace has become a pile, when you cannot tell what you are looking at, or when you want a smaller working set. Not for filing new captures (see capture-without-sorting) and not for connecting notes to each other (see knowledge-gardening-with-the-graph).
compatibility: Glassy cloud or self-host; no agent or AI required for the base loop. Notes, Documents, Keep, Archive, Trash, Tags, and Search exist on every instance. Trash behaves according to the account's auto-empty setting, so the card treats archiving as the default.
metadata:
  status: draft
  family: personal-knowledge
  works_with: cloud,self-host
  requires: none
  capabilities: notes,documents,keep,tags,archive,search
  time_minutes: "30"
  risk: medium
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# Clear the desk

## Promise

Every item you looked at has one written disposition — kept, filed away, or gone — and your working set is small enough to see at a glance.

## For

You open your workspace and cannot tell what you are looking at: notes from months ago, half-read bookmarks, documents you forgot you wrote. You want a smaller working set, not a new filing system.

If you are saving new material and want it findable without filing, use **capture-without-sorting** instead. If your notes are all present but point at nothing, use **knowledge-gardening-with-the-graph**. If you are bringing a library in from another app, use **move-in-with-your-notes**.

## Works with

Cloud or self-host. **No agent and no AI is needed** for the base loop. The card uses four things that exist on every instance: Notes, Archive, Trash, and tags. Deleting has account-level consequences, so archiving is the default here and deleting is a decision you make out loud.

## Where in Glassy

Notes · Keep (saved links) · Documents · Archive · Trash · Tags · Search

## Choose your way

| If this is true now | Use this path |
|---|---|
| You want to do it yourself | Base loop below |
| An agent may read your workspace | It gathers candidates into a list; you give every item a disposition |
| Meaning search is unavailable or degraded | Browse by newest-first and by tag instead of searching |
| There are hundreds of items | Reduced route: one screen, not the whole library |
| You are on a shared Glassy | Clear only your own space |

**Default:** the base loop, scoped to one screen. Ask only for the fact that changes the route — usually the scope, because "all of it" is not a safe starting point.

## Before you start

1. **Scope it.** Write down what "the desk" means this time: one tag, one week, or one app surface. Default: the last 30 days of your own notes and saved links.
2. **Pick where kept items live.** Default: tag them `keep`. Pin at most three.
3. **Know where deletion goes.** Deleted notes land in Trash, and Trash empties itself automatically after 30 days unless you turn that switch off in **Settings → Connections & data → Import & export**. If an item might matter later, file it away instead.

## The loop

1. **Search → describe what you keep meaning to deal with.** Search for the topic you have been avoiding. If meaning search is unavailable, the app says so — stop searching and browse Notes by newest-first instead. *Artifact: the list you will work through.*
2. **Keep → add your saved links to the same list.** Open Keep and bring in the bookmarks you actually saved. Do not aim to see everything; aim at one screen. *Artifact: one list of notes, links, and documents.*
3. **Decide each item in one of three ways: keep, file away, or delete.** Write the word next to the item so you never make the same decision twice. Keep = still live, tagged `keep`. File away = archive; it keeps its content, its tags, and its place in search. Delete = only what you would genuinely not miss. *Artifact: every item on the list carries one of the three words.*
4. **File away what you decided to file away.** Archive from the item's own menu. Archive is reversible: the content, the tags, and the search entry all survive. *Artifact: filed items out of the working space and still readable.*
5. **Delete only what you decided to delete.** In Notes, deleting sends the item to Trash. In Keep, removing a bookmark files it in the library's archive, and a hard delete is a separate, deliberate second action. *Artifact: the chosen items gone from the desk, recoverable until the trash sweep runs.*
6. **Make the kept set visible.** Tag kept items `keep`, or pin at most three of them. A working set with no visible label is still a pile. *Artifact: a working set you reach in one click.*
7. **Write the sweep down.** Make a note titled "Desk sweep — <date>" with three lines: kept, filed away, deleted — and one line for anything you want to reconsider. *Artifact: the sweep record.*
8. **Check the result by looking.** Open Notes, confirm the working set, then open one kept item and one archived item. A success message is not the check. *Artifact: a desk you have seen, not one you were told about.*

## You end with

A dated sweep note (kept, filed away, deleted, and anything to reconsider) · the kept set visible under one tag or up to three pins · archived items still searchable · deleted items in Trash with the auto-empty behaviour understood.

## Customize

- **Scope** — one tag, one week, or one surface. Default: one tag.
- **The keep word** — `keep` by default; `current` or `active` also work. One word, not a scheme.
- **Delete or file away** — default file away; delete only what you would not miss.
- **The sweep record** — one rolling note, or one note per sweep. Default: one dated note per sweep.
- **Trash safety** — turn off the automatic emptying of Trash in **Settings → Connections & data → Import & export** if you want a longer recovery window.
- **With an agent** — it assembles the list and drafts the decisions; you confirm every item.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

Every item you looked at has one recorded disposition, the kept set is visible from one tag or up to three pins, and nothing was hard-deleted without your own explicit yes.

## Variants

- **Reduced route (ten minutes)** — one tag only, finished before you touch anything else. A small completed sweep beats a large unfinished one.
- **A shared Glassy** — clear only your own space. When an admin looks after another member's space, that member sees it and it is written to the activity log.
- **With an agent** — the agent gathers and sorts; it archives only after your yes and never hard-deletes.
- **Nothing needs deleting** — if everything can be filed away or kept, delete nothing. That is a complete outcome, not a failure.

## If it didn't work

- **The list is too big to finish.** Re-scope to one tag or one week, and carry the sweep record forward instead of restarting the list each time.
- **You cannot remember what an item was.** Search its title; if meaning search is degraded, look in Keep by domain, or sort by date saved.
- **You deleted something you wanted.** Check Trash and restore it. After the automatic emptying sweep it is gone — unless you turned that off.
- **The desk looks the same.** Most likely nothing was filed away, or the kept set has no visible label. The promise is a smaller working set, not an empty history.

## Do not

- Hard-delete to make a number look better.
- Archive in bulk without looking; hidden is not the same as handled.
- Rename or restructure the library during the sweep — that is a different job with a different risk.
- Let an agent delete, publish, or share anything without your separate yes.
- Treat a success message as a receipt instead of a check.

## Agent prompt

If an agent gathers or sorts your workspace, use [prompt.md](prompt.md). It must not delete, publish, or share, must show the list before changing anything, and must record every disposition it applied.

## Evidence

See [TESTED.md](TESTED.md). This card is source-reviewed only: it has not been run on a live instance or with a participant, and it stays unpublished until the first-run cases there pass.
