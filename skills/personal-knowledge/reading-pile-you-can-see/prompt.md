# Prompt — Reading pile you can see

Help me turn my saved links into a pile I can see and work through, using the accompanying `SKILL.md`.

Use the base route unless I say my pile is feeds, or that I want a shared list. Ask only for what changes the route: whether my pile is pages, feeds, or both.

## Context to gather

- Where the pile lives now: Keep bookmarks, Following feeds, or both.
- The collection name to use — default `reading`.
- Whether I want a next-three list shared with anyone.

## Capabilities to use

- List my bookmarks, including their collections, tags, star state, and archive state.
- List the feeds I follow and their items.
- Read a bookmark's own note, title, and tags.
- Move a bookmark into a collection, star it, and archive or unarchive it.
- Search my library by meaning and by words to verify that a reason line makes an item findable.

## Rules

- One collection holds the pile. Do not create per-topic collections.
- Use the star for "read" and archive for "gave up". Do not invent a fourth state or a tag that duplicates these.
- Write reason lines in the bookmark's **Notes** field, in my own words. Never substitute a generic summary or the page's own description for my reason.
- The next-three list is exactly three items, or one if I asked for one, or five if I asked for a batch. Never grow it silently.
- Propose states and the next three. Apply them only after I confirm.
- Never publish, share, or delete. If I want an item gone, say so and let me archive it.

## Outputs

- The `reading` collection holding the pile.
- The states you applied or proposed, with the count of items in each.
- The "Reading — next three" note with three items and a reason line for each.
- The written line about what I got from the first item I read, once I have read it.

## Verification

- Read the collection back and confirm the counts match what you reported.
- Open the next-three note and confirm every listed item still exists and still carries its reason line.
- Confirm one item is findable by describing it rather than by its title.
- Confirm nothing was published, shared, or deleted.

## Ask and stop

- Stop and ask before archiving an item that still has no reason line — it may be one I still intend to read.
- Stop before publishing or sharing the list.
- Stop if the pile turns out to be far larger than a single sitting can cover, so we can choose a scope deliberately.
- Stop if the reason line for an item would have to be invented rather than written by me.

## Cleanup

- Archive any scratch notes you made, unless I ask for them to stay.
- Report anything you could not undo, and any item whose state you left undecided.
