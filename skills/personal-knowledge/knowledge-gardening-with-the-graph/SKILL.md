---
name: knowledge-gardening-with-the-graph
description: Tend a Glassy knowledge base using its link graph — find the notes that anchor everything and the material nothing connects to, then add links deliberately and watch the shape change. Use when your notes exist but nothing relates to anything, when you want to build or repair maps of content, or when you want to see how connected your library really is. Not for clearing a pile and not for capturing new material.
compatibility: Glassy cloud or self-host; the base loop needs no agent and no AI. The link graph spans notes, documents, Keep bookmarks, and Obsidian vault files, and is built from wikilinks in note bodies. The graph view lives in the knowledge-base view; the graph also reads from the index, so it works with Obsidian closed.
metadata:
  status: draft
  family: personal-knowledge
  works_with: cloud,self-host
  requires: none
  capabilities: graph,notes,documents,links,backlinks,search
  time_minutes: "25"
  risk: low
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# Knowledge gardening with the graph

## Promise

You know which of your notes anchor everything, which material nothing connects to, and you have added links that a stranger could follow.

## For

Your notes are all there, but nothing points at anything. You cannot tell which notes are the load-bearing ones, and you cannot find the material you saved in February that has never been connected to anything. You want to fix the shape, not to reorganise the content.

If the problem is too much material and no decisions, use **clear-the-desk** instead. If you want to bring material in from elsewhere, use **move-in-with-your-notes**.

## Works with

Cloud or self-host. **No agent and no AI is needed** for the base loop. The link graph spans notes, documents, saved bookmarks, and Obsidian vault files, and is built from wikilinks in the body of a note. It reads from the index, so it works with Obsidian closed.

## Where in Glassy

Knowledge-base view (graph panel) · Notes · Documents · Keep · Vault Browser · Search

## Choose your way

| If this is true now | Use this path |
|---|---|
| You want to do it yourself | Base loop below |
| An agent may read your library | It reports hubs, orphans, and link suggestions; you make the edits |
| Your material lives in Obsidian | Vault route: the graph already reads your vault's wikilinks |
| You cannot use the graph view | Text route: every graph fact is available as a list |
| You have minutes, not an afternoon | Reduced route: one orphan cluster |

**Default:** the base loop, one cluster at a time. Ask only for the fact that changes the route: whether your material is in Obsidian or in Glassy, and how long you have.

## Before you start

1. **Know what a link is here.** The graph is built from wikilinks written in a note's body — `[[Note Title]]` — not from folders, tags, or dates. Two notes in the same folder are not connected; two notes that name each other are. A link to a Glassy note or document resolves on its exact, unambiguous title; a link to a vault file resolves by its path, then by a path relative to the linking file, then by a unique filename.
2. **Check the graph once before changing anything.** Open the graph panel in the knowledge-base view. Read the counts: how many nodes, how many edges, how dense, how many orphans, and which item is the hub. *Artifact: the before-numbers, written down.*
3. **Choose your scope.** One subject, one tag, one folder. Default: the tag you use most.

## The loop

1. **Read the shape.** Open the graph panel and record the counts: nodes, edges, density, average connections, orphan count, and the top hub. Also read the list of most-connected notes — those are the anchors people reach for. *Artifact: the before-numbers and the list of anchors.*
2. **Pick one anchor and read it properly.** Open the hub note and read its whole body. Does it deserve to be a hub, or is it a hub by accident? Decide whether it is a map (an index of what exists), a source (the real content), or neither. *Artifact: one anchor classified as map, source, or neither.*
3. **If it is a map, make it a map.** A map note lists what exists and links to it, with one line saying what each linked thing is for. If it is not a map, do not turn it into one — instead make sure it is linked *from* the thing that is a map. *Artifact: one map note with links and a line per link.*
4. **List the orphans.** Open the orphans list: material with no inbound and no outbound link. Read the first five titles. For each, write one line: what it is, and which existing note it belongs with — or that it belongs nowhere yet. *Artifact: five orphans, each with a proposed home or an explicit "not yet".*
5. **Make the links, by hand, in the body.** Open the note that should mention it, and add a `[[wikilink]]` in the sentence where it belongs. A link you add at the bottom of a note is a link nobody will follow. *Artifact: real links, in context.*
6. **Do not link to things that do not exist yet.** A link whose target does not resolve still records your intent, but it does not become a node and it will not show you a path. If the target note is missing, write the target as plain text until it exists. *Artifact: links that resolve.*
7. **Watch the numbers move.** Re-open the graph panel. The edge count should have risen and the orphan count fallen. If orphans did not move, your links did not resolve — check the exact target title. *Artifact: the after-numbers.*
8. **Find one path that proves the work.** Pick two notes that should now be connected, and look for the path between them. An empty result means they are not connected, whatever the counts say. *Artifact: one demonstrated path.*
9. **Record the session.** Add a dated line to a gardening note: what you linked, what you left, and what you will do next time. *Artifact: the gardening note.*

## You end with

Before- and after-numbers from the graph panel · one anchor classified and, if it is a map, a map note with links and a line per link · five orphans with a proposed home or an explicit "not yet" · links that resolve · one demonstrated path · a dated gardening note.

## Customize

- **Scope** — one subject, tag, or folder per session. Default: one tag.
- **What a hub should be** — a map (index of what exists) or a source (the real content). Default: map for a note whose purpose is orientation.
- **How many orphans per session** — five by default; ten if you are in a rhythm.
- **Link shape** — one link per relationship, in the sentence where it belongs. Default: no link lists at the bottom of a note.
- **The gardening note** — one rolling note or one per session. Default: one rolling note.
- **With an agent** — it reports hubs, orphans, and suggested links; it proposes, you write.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

The edge count is higher and the orphan count lower than before, at least one link you wrote resolves and can be followed from its note, and you have shown a path between two things that were previously unconnected.

## Variants

- **Your notes live in Obsidian.** The graph already reads your vault's wikilinks, so linking happens in Obsidian as usual and Glassy shows the result from its index. Nothing needs copying. Linking inside a vault file that Glassy has indexed creates the edge.
- **Text route.** If the graph view is not usable, ask for the same facts as a list: the most-connected notes with their counts, the orphans with their titles, and the links out of and into one note. Every conclusion the graph panel supports is available as text.
- **Reduced route (ten minutes).** One orphan cluster: read five orphans, link two of them into one existing note, confirm the count moved.
- **Documents and bookmarks count too.** The graph spans notes, documents, and saved bookmarks, not only notes — a saved link can be a node in the map.
- **With an agent.** The agent lists hubs, orphans, and the links it proposes, and changes nothing until you confirm. It does not write links into your notes on its own.

## If it didn't work

- **The orphan count did not change.** The link did not resolve. A link to a Glassy note or document needs its exact title and that title must be unambiguous; a link to a vault file needs its path, a path relative to the linking file, or a unique filename. A target that exists twice, or not at all, stays unresolved. Fix the target text, or write it as plain text until the note exists.
- **You linked two notes that have nothing to do with each other.** The graph is honest but it is not meaningful. Undo the link rather than defending it.
- **The hub is a note nobody opens.** Centrality counts links, not usefulness. If the top hub is not the note you actually start from, make that note a map instead and let the graph follow.
- **Your library is mostly orphans and you cannot fix it.** That is a normal state for a capture-heavy library. Fix one cluster and stop; a graph with a few good links beats a graph with hundreds of weak ones.
- **The graph looks stale.** It reads from the index. Give the index a moment after a large import, then look again.
- **You added links and nothing improved.** The graph measures connectivity, not usefulness. Check that a person following a link from a note lands somewhere that answers the question the link sits next to.

## Do not

- Link to notes that do not exist, or with target text you are not sure about.
- Add a link list at the bottom of a note and call it a map. Put each link where it belongs in the prose.
- Edit notes to serve the graph's shape. The graph describes your library; it does not get a vote on your library.
- Turn every orphan into a link just to lower a number. Some material legitimately has no home yet.
- Let an agent write links into your notes without showing you each one first.

## Agent prompt

If an agent surveys the graph or proposes links, use [prompt.md](prompt.md). It must report hubs, orphans, and paths as text, propose links rather than writing them, and never edit your notes without your confirmation.

## Evidence

See [TESTED.md](TESTED.md). This card is source-reviewed only: it has not been run on a live instance or with a participant, and it stays unpublished until the first-run cases there pass.
