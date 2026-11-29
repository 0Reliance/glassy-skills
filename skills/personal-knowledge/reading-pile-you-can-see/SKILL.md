---
name: reading-pile-you-can-see
description: Turn a pile of saved links into something you can see and work through — one reading pile with states you can read at a glance, a short next-three list, and a record of what you finished. Use when you have saved a lot of things and cannot tell what is still unread, when you want a reading list rather than a bookmark dump, or when you need to hand someone else a readable list. Not for capturing new links as they happen and not for tidying an existing note library.
compatibility: Glassy cloud or self-host; no agent or AI required for the base loop. Glassy Keep (bookmarks, collections, the reader view) and the Following view carry the pile; tags and archive states carry the reading states. AI Tag is optional and only helps if a model is configured in Settings.
metadata:
  status: draft
  family: personal-knowledge
  works_with: cloud,self-host
  requires: none
  capabilities: keep,notes,tags,collections,feed,search
  time_minutes: "20"
  risk: low
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# Reading pile you can see

## Promise

One place shows every saved thing you meant to read, each marked with the state it is in, and a short list of what to do next.

## For

You have saved a lot of pages and cannot tell which you have read, which you have given up on, and which one is actually next. You want a list you can read in one glance, not a bookmark graveyard.

If you are saving new material as it happens, use **capture-without-sorting** instead. If your problem is notes rather than links, use **clear-the-desk**. If you want the list to feed a schedule, use **plan-your-week**.

## Works with

Cloud or self-host. **No agent and no AI is needed** for the base loop. Two things make the pile visible: Keep's collections and filters, and the archive and star states on each saved item. AI Tag is optional and only available if a model is configured.

## Where in Glassy

Keep (collections, filters, reader view) · Following (feeds and Public Windows) · Tags · Search · Archive

## Choose your way

| If this is true now | Use this path |
|---|---|
| You want to do it yourself | Base loop below |
| An agent may read your library | It drafts the states and the next three; you confirm both |
| Your pile is mostly feeds rather than saved pages | Keep route still applies; the Following view is where feed items land |
| Meaning search is unavailable | Filter by collection, tag, star, or archive instead |
| You want a printed or shared list | Share the list note, not the whole library |

**Default:** the base loop. Ask only for the fact that changes the route: whether your pile is pages, feeds, or both.

## Before you start

1. **Gather the raw material.** Open Keep. Also open Following if you follow feeds. Do not tidy yet.
2. **Pick one collection name** for the pile. Default: `reading`. One collection, one meaning.
3. **Decide the states you will use.** Default: `read` (starred or a `read` tag), `reading` (the pile itself), `gave-up` (archived). Three states, no more.

## The loop

1. **Keep → collect everything into one collection.** Put every saved item you meant to read into `reading`. Feeds stay in Following; copy the feed items you want tracked into the same collection so the pile has one home. *Artifact: one collection holding the whole pile.*
2. **Give each item one state, in the cheapest way available.** Use the star for "read" (one click, visible in the Keep grid) and archive for "gave-up" (recoverable, and it leaves the pile). Leave the rest in the collection as "reading". Do not tag each item individually if the star will do the work. *Artifact: every item in one of three states.*
3. **Set the states you can see.** Use the Keep filter bar to show the collection, then the starred filter for what you have read and the archived filter for what you have given up on. If your states are invisible in the grid, they are not states. *Artifact: a view where the pile and the finished items can each be seen on their own.*
4. **Find the pile's size.** Count what is in the collection. Say the number out loud. A pile of 40 items is a different project from a pile of 8. *Artifact: a count.*
5. **Write the next three.** Make a note titled "Reading — next three" listing the three items you will actually read, and why each one is worth your attention — one line each, in your own words. If the pile is bigger than three, that is fine; the list stays three. *Artifact: the next-three note.*
6. **Add a reason line to each of the three.** Open the item's **Edit** view in Keep and write one line in its **Notes** field about why you saved it. That line is what you will search for in three weeks when you have forgotten the title. *Artifact: three items with a reason line.*
7. **Read one and mark it.** Read the first item, then star it and remove it from the collection or leave it starred. Then write one line in the note about what you got from it. *Artifact: one completed item and a line about it.*
8. **Close the loop on the pile.** Move the item you finished out of `reading` into a `done` collection, or leave it starred and delete it from `reading`. Update the next-three note: promote the fourth item and say why it made the cut. *Artifact: a next-three note that is still true.*
9. **Check by looking.** Open Keep and read the pile the way a stranger would: what is waiting, what is done, what is next. A state you cannot see in the interface is not a state. *Artifact: a pile you can describe in one sentence.*

## You end with

The `reading` collection holding the pile · visible states (star, archive, and optionally a `done` collection) · a "Reading — next three" note with three items and a reason line each · one written line about what you got from the first item you read · a count you stated out loud.

## Customize

- **The collection name** — `reading` by default; `to-read` or `queue` also work. One name.
- **The states** — star for read, archive for gave-up, the collection itself for reading. Default: those three.
- **How items get their reason line** — the **Notes** field in a bookmark's Edit view. Default: one sentence, written at save time or when you pick it up.
- **The next-three length** — three by default; one if you only have time for one, five if you are batching.
- **Feeds** — feed items can be copied into the same collection so they mix with pages, or left in Following and checked on their own schedule. Default: leave them in Following.
- **With an agent** — it drafts states and proposes the next three from your reason lines; you approve both.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

You can open Keep and say, in one sentence, how many things are waiting, which you have read, which you have given up on, and which three you are doing next — without opening a single item.

## Variants

- **Feeds only.** The Following view carries RSS feeds and Public Windows you follow. Apply the same three states there, and check it on its own cadence — a feed is a stream, not a queue.
- **Shared list.** Put the next-three note in a document and share that with the people who need it, using their own access. Never share an account, and share the list rather than the whole library.
- **Long articles.** Keep's reader view gives a table of contents, saved highlights, font controls, and keyboard shortcuts for scrolling, font size, and closing. Read in it, or take the reason line to a note in your own words — either way the note is what stays findable.
- **Reduced route (five minutes).** Count the pile, star nothing, write one next-three note with three items. That alone satisfies the promise.
- **With an agent.** The agent reads your collection and your reason lines, proposes states and a next three, and changes nothing until you say so.

## If it didn't work

- **The pile still looks the same.** The states are invisible in the grid. Star and archive are visible; a tag you invented is not. Move your states onto the star and archive instead.
- **You cannot tell which items you already read.** Some readers are not in the collection because they were archived as "gave-up" and some were never collected at all. Read the archived filter once and decide, per item, whether it was read or abandoned.
- **The next-three note went stale.** That is expected. Rewrite it when you finish an item rather than adding to it — a list that only grows stops being a plan.
- **Search cannot find a saved page by description.** A saved page with no reason line has little text to match. Add the line in its **Notes** field and it becomes findable.
- **You have more items than you can tag.** Do not tag them. Collection plus star plus archive is the whole system; a fourth state is a chore, not a system.

## Do not

- Create a collection per topic. One pile, one collection.
- Use tags to mark reading state when the star and archive already do it — tags that duplicate states drift apart from them.
- Archive something you still intend to read. Archive means gave up.
- Keep the "read" items inside the pile forever; a pile that never empties stops telling you anything.
- Let an agent star, archive, or publish on your behalf without confirming the states.

## Agent prompt

If an agent drafts states or the next-three list, use [prompt.md](prompt.md). It must read the collection and reason lines, propose rather than apply, and never publish or share anything.

## Evidence

See [TESTED.md](TESTED.md). This card is source-reviewed only: it has not been run on a live instance or with a participant, and it stays unpublished until the first-run cases there pass.
