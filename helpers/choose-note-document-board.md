# Choose note, document, or board

## Purpose

Decide what kind of artifact a workflow should leave behind, and where it should live.

## When to use

- Whenever a workflow's step says "make a page", "write it up", "build a board", or "put it somewhere".
- Before creating a second artifact that could have been an update to the first.
- When a card's "Artifacts" section names a shape and you need to know which one the wording means.

## Inputs

| Input | Notes |
|---|---|
| What the artifact is for | The job it does after this workflow ends. This decides the shape. |
| Who reads it | Only you, the person, a group, or the public. |
| How long it stays useful | A moment, a week, a season, forever. |
| Whether it must be edited later | Edits by a human, edits by an agent, or neither. |
| Whether it needs structure | Prose, items, or a visual layout. |
| Whether it will be searched | If yes, it must be text-searchable in its own right. |

## Procedure

1. **Pick the shape by what the reader does with it.** A note is a short written thing — a capture, a summary, a record, something to find later. A document is a long written thing — something that gets revised, shared, cited, and read closely. A canvas board is a visual layout — columns, status, several cards at once, one screen.
2. **Pick the note type inside the note.** Text for prose. Checklist when the body *is* the list of items — a checklist note's items are its body, not a section of prose that describes them. Canvas for a board. The available types are fixed; an unrecognized type falls back to text rather than failing.
3. **Pick the lane.** `shared` is the working space the person sees and searches. `own` is the agent's own space — out of the person's everyday notes, search, and assistant, but visible to them in their agent settings. `archive` is finished working papers, still findable, reversible. Default to `shared` when a person is meant to use it.
4. **Check the fit before creating.** A note's content limits, tag count, and attachment rules are published in the capability manifest. A board that references an image must point at a path this instance serves, and every absolute URL on the page must be on the instance's allowed-origin list or the whole board will refuse to render.
5. **Do not create a second copy of something that exists.** If the artifact is already there, update it. Use [safe-upsert-and-identity](safe-upsert-and-identity.md) to decide.
6. **Give it a title that will be found later.** The title is what a person scans and what a search shows. A title that only makes sense to the writer is a title that will not be found.
7. **Place it where the person will look.** A pin, a tag, a folder, or a link from a hub note. An artifact nobody can find is not a deliverable.

## Output

A decision with four parts: **shape** (note, document, or canvas), **type** (text, checklist, canvas, …), **lane** (`shared`, `own`, `archive`), and **placement** (title, tag, folder, pin, or link from where it will be looked for).

## Check

- Could a reader tell what this artifact is from its title and type alone?
- Is it in the lane its audience needs — and, if it is `own`, does the person know it exists and where to look?
- If it is a board: does it actually render as a board, and does every image and absolute link resolve on this instance?
- If it is a checklist: are the items the body, rather than a description of items?
- Will the promised content fit the published limits for that shape?

## Common mistake

Making a board when a note would do, or the reverse. Boards are strong for "show me the current picture" and weak for "I need to find and read this in three months". A board is also harder to search and harder to edit than a note, so a board that exists to hold a list is a list the reader cannot search.

## Used by

`one-board-for-one-project` · `question-to-brief` · `idea-to-draft` · `reusable-asset-shelf` · `daily-agent-brief` · `morning-page-refreshes`
