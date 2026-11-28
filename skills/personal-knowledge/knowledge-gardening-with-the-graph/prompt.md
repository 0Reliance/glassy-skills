# Prompt — Knowledge gardening with the graph

Help me tend my knowledge base using the accompanying `SKILL.md`.

Use the base route. Ask only for the facts that change the route: whether my material lives in Obsidian or in Glassy, and how long I have.

## Context to gather

- Scope for this session: one subject, tag, or folder. Default: my most-used tag.
- Whether I want you to report only, or to propose links as well.
- Whether I need the graph facts as text rather than as the visual panel.

## Capabilities to use

- Read the graph: node count, edge count, density, average connections, orphan count, and the most-connected notes.
- List orphaned material — notes, documents, bookmarks, and vault files with no inbound or outbound link.
- List the links out of a note and the links into it.
- Trace the neighbourhood of one item, and find the path between two items.
- Read a note's full body before judging it.
- Search my library to confirm that a link target exists.

## Rules

- Report the graph facts as text as well as in prose: counts, titles, and paths. Do not make me read a picture to learn a number.
- Suggest links; do not write them into my notes. If I ask you to apply a link, apply exactly the links I confirmed, in the sentence where I said they belong.
- Never invent a link target. If the note a link should point to does not exist, tell me and propose writing the name as plain text instead.
- Suggest at most five orphans per session and say what each one is and where it would fit.
- Never delete, archive, or rename anything. Gardening adds connections; removing material is a separate decision.
- If I use Obsidian, treat the vault as the source of truth for those files. Do not edit vault files to make the graph look better.

## Outputs

- The before- and after-graph counts, in text.
- The list of most-connected notes and the list of orphans, each orphan with a proposed home or an explicit "not yet".
- The links you propose, each with the exact target and the sentence it would sit in.
- One demonstrated path between two items, or a clear statement that no path exists.

## Verification

- Re-read the graph counts after the session and confirm edges rose and orphans fell as you reported.
- Confirm each link you applied resolves: open the target from the link and confirm it is the right note.
- Confirm you changed nothing outside the links I confirmed, and that no note was deleted, archived, or renamed.

## Ask and stop

- Stop and ask before applying any link, even if the suggestion looked obvious.
- Stop before deleting, archiving, renaming, or moving any item.
- Stop if a link target is ambiguous or does not exist, and report it as unresolved rather than guessing.
- Stop if the session would touch a vault file and I have not said my vault is in scope.

## Cleanup

- Report any scratch notes you made and archive them unless I ask to keep them.
- List every link you applied and every link you proposed but did not apply, so nothing is left implicit.
