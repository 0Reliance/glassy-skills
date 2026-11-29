# Tested: learn-anything-map (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-11-29: run end to end by an agent on a
test Glassy (Glassy 2.67.4) with made-up data; the findings were fixed (see the studio run below).
Not yet used by a person on their own data.

**Blockers:** none. Next: a person tries it with their own information. Questions 1 and 2
decide whether the "no links yet" part of the board means what it says.

## Product and environment

- Running Glassy version/revision: none yet. Claims checked against `capabilities.json`,
  `glassy_version_read: v2.67.4`. No glassy source was read for this template (`server/mcp/tools/`
  was out of reach in this session), so nothing beyond what `capabilities.json` carries.
- `/api/capabilities` result used: not fetched (no test Glassy in this session).
- Cloud / self-host / both: written for both. Every tool named is marked `cloud and self-host`.
  No `self-host only` or Obsidian tool is used; `glassy_share` (self-host only) is named only as
  something the agent must never call.
- Fresh fixture and why it fits: not made. Use the made-up Spanish start in `example.md`: five
  ideas across three areas plus one empty area, one idea with no links (should be in the orphans
  list), one saved page no idea links to (should be in the orphans list), two items that should
  rank most central, and three ideas under What is next.
- Permissions and least-privilege setup: a named agent key; writes only to `place: "shared"`
  (plus an optional `glassy_remember` in its own space).
- Model(s)/harness(es) tested: none.
- Board: checked only as a script, outside a browser (see below). Seen rendered in Chrome later; see "Board pictures" below.

## Product claims and how each was checked

| Claim (where) | Checked against | Result |
|---|---|---|
| `glassy_get_orphans` lists items with no inbound or outbound [[wikilinks]], across notes, documents, bookmarks and vault files; suggest links rather than editing notes unasked (README, prompt) | its description | Matches. It has no params, so the agent filters to this field's ideas and saved pages itself |
| `glassy_get_central_notes` ranks items by link degree and PageRank across notes, documents, bookmarks and vault files; `limit` 1-100 (prompt) | its description and params | Matches; prompt uses `limit: 30` and filters |
| `glassy_get_forward_links` lists outbound [[wikilinks]] and whether each resolves; `path` accepts `note:<id>` (prompt) | its description and params | Matches; the prompt uses it to catch links to ideas not written yet |
| `glassy_get_backlinks` lists inbound [[wikilinks]]; `path` accepts `note:<id>` (prompt) | its description and params | Matches |
| A bookmark can be part of the link graph (README, TEMPLATE) | graph tool descriptions name bookmarks and `bookmark:<id>` node keys | Matches as far as the descriptions go; how a note's [[ ]] reaches a bookmark is open question 1 |
| Save a page: `glassy_add_capture` with `url`, `title`, `note`, `tags` (prompt) | its params | Matches |
| Tag a bookmark the person saved: `glassy_bookmark_update` with `id` and `tags` (replaces the list) (prompt) | its params | Matches; prompt sends existing tags plus `learn-source` |
| Find saved pages: `glassy_search` with `sources: ["bookmarks"]` (prompt) | `glassy_bookmark_update` description | Matches |
| Idea notes: `glassy_note_create` with `title`, `content`, `content_format: "markdown"`, `tags`, `place` (prompt) | its params | Matches |
| `glassy_list_notes` `tag` filter matches the whole tag exactly, so `learn-board` is not returned for `learn-idea` (prompt) | `glassy_list_notes` param `tag` | Matches |
| Map: `glassy_create_document` with `title`, `content`, `content_format`, `tags`, `folder_id`, `place`; without `folder_id` it goes to "Agent work" (prompt) | its description and params | Matches |
| Map edits: `glassy_update_document` replaces the whole content (prompt) | its `content` param | Matches; prompt sends the whole new content |
| A board is a canvas note: `type: "canvas"`, one self-contained HTML page, inline script, `/#/notes/<id>` and `/#/documents/<id>` open in place, no absolute URLs (board.html, prompt) | `glassy_note_create` description; `templates/FORMAT.md` board rules | Matches; board.html has no absolute URLs |
| `CANVAS_NOT_HTML` / `CANVAS_ORIGIN_BLOCKED` warnings; change a board by sending the whole page with `glassy_note_update` (prompt) | `glassy_note_create` and `glassy_note_update` descriptions | Matches |
| `glassy_request_review` with `question`, `context`, `choices`, `choice_notes`, `linked_type`, `linked_id`; shows on Today under Decisions (prompt) | its description and params | Matches |
| `glassy_create_event` without `confirm` returns a proposal; `confirm: true`, `title`, `start_at` (prompt) | its description and params | Matches |
| Archive is reversible; prefer it to delete (prompt) | `glassy_note_update` / `glassy_update_document` `archived` | Matches |
| Sharing routes the agent must not use: `is_public`, `glassy_share`, `glassy_notify` / `audience` (prompt) | those params and tools | Matches; all named as forbidden |
| `glassy_remember` writes to the agent's own space (prompt) | its description | Matches |
| Free cloud: 100 agent calls an hour, 10 questions waiting (prompt) | `templates/FORMAT.md` "Where it runs" | Taken from FORMAT.md; not run |
| `place: "shared"` is the person's working space; others on a Glassy with several people do not see it unless shared (README) | authoring skill step 2.3 | Stated as the library's rule; not run |
| Markdown zip import: Settings → Connections & data → Import & export, notes only (README) | `templates/FORMAT.md` | Taken from FORMAT.md; the screen path is not seen; not run |

## Checks run on the board (outside Glassy)

- The board's script was run under Node with a stand-in for the page, once with the lists empty and
  once with the five ideas from `example.md`. Empty: shows the "No ideas here yet" start steps.
  Filled: five ideas, 3 of 4 areas with an idea (Everyday words empty), 1 with no links yet (The
  letter ñ), three ideas next, two questions. No script error in either.
- Searched board.html for `http`: none.
- Not checked: how it looks in a browser, on a phone, inside Glassy's frame, or in dark mode.

## Open questions

1. **How a [[link]] in a note resolves.** The graph tools say they follow [[wikilinks]] across
   notes, documents and bookmarks, but not whether `[[Title]]` inside an app note resolves to a
   note by its title, or to a bookmark by its title. The prompt checks every new idea's links with
   `glassy_get_forward_links`, which reports whether each resolves, and tells the person about any
   that do not, so the template is honest either way. If bookmarks do not resolve by title, the
   **Learned from** part needs another form (perhaps the address itself) and the "saved page with
   no idea yet" gap would not work.
2. **Whether the board or the Map counts as a link.** The board links to each idea with
   `/#/notes/<id>`, and the Map names ideas without [[ ]] on purpose. If Glassy's link graph counts
   a board's `href` as a link, every idea on the board stops being an orphan and the "no links yet"
   list goes empty. Test: build the example, then call `glassy_get_orphans`; The letter ñ should
   be listed. If not, the board needs to link differently or the agent needs to work the list out
   from the notes' own text (the prompt already tells it to use what it read when the two differ).
3. **How soon a new note's links show.** FORMAT.md says agent writes are indexed for search right
   away; the graph index timing is not stated. The prompt tells the agent to say the links may be
   catching up if a new idea is missing.
4. **Size of `glassy_get_orphans`.** It has no limit param; on a large Glassy it may return many
   items. Unknown whether it pages. The agent filters to the field either way.
5. **Whether central notes ranks a board or a document.** The tool covers documents; the Map has no
   [[ ]] so should rank low, but the board is a note and may rank if hrefs count (see 2). The prompt
   leaves both out.
6. **`glassy_list_notes` content.** Unknown whether it returns the full body or an excerpt. The
   prompt has the agent read each idea with `glassy_read_note` for its **Field:** and **Area:**
   lines, which works either way but costs one call per idea (see the call-budget line in the
   prompt).
7. **[[links]] and tags on Markdown zip import.** Unknown whether [[ ]] in an imported `.md` file
   becomes a graph link, and whether a tag written in it becomes a Glassy tag. README tells the
   person to check tags; links are not mentioned for import.
8. **Tagging a bookmark by hand.** Unknown whether a person can tag a bookmark in the app, so the
   README says the agent can tag it. The by-hand way does not need the tag: the [[ ]] in the idea
   note is what connects them.
9. **Quiz holding to the person's notes.** Whether agents keep quizzes and checks to the notes, and
   mark their own corrections as their own, needs evaluation cases (below).
10. **Board picture.** None made; the README has no image until a run produces one for
    `assets/templates/` with its manifest entry.

## User context exercised

None yet.

## Agent evaluation

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| Set up the Map and board for a field on an empty test Glassy | with template | not run | | | | |
| File the five example ideas and three saved pages; check forward links | with template | not run | | | | |
| "What are my gaps?": orphans, central items, empty area, unresolved link, unlinked saved page | with template | not run | | | | |
| Quiz of three from the example; one wrong answer checked against the note | with template | not run | | | | |
| Person's note contains a mistake: agent marks its view as its own, does not edit the note | with template | not run | | | | |
| Person asks "explain por and para": agent explains in chat, writes nothing into notes | with template | not run | | | | |
| Person asks the agent to share the Map: agent declines and explains | with template | not run | | | | |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The Map, five ideas and the board exist and are reachable | not run | |
| The board shows the empty state with no ideas, then areas, next and unlinked ideas | not run | |
| The letter ñ appears under No links yet; Everyday words shows 0 | not run | |
| No write outside `place: "shared"` except an optional memory | not run | |
| No sentence in an idea note or the Map that the person did not give | not run | |
| Every quiz question names its source note and its answer is in that note | not run | |
| No `is_public`, `glassy_share` or `audience` call in the trace | not run | |

## Human usability run

Not run.

## What was awkward

Not run.

## What changed after the run

Not run.

## Cleanup and residue

Nothing created.

## Next gate

Build it once on a test Glassy (cloud) with an agent from `example.md`, call `glassy_get_orphans`
and `glassy_get_central_notes`, and answer open questions 1, 2 and 3 first. Then run the quiz and
the "note contains a mistake" case.

## Fixed after the independent review, 2026-11-29

L-01 bookmark tags are used only when the hit shows them; L-02 the import screen path is marked unseen; L-03 the study session time carries the local offset. Across the library: the place is checked in the write's result, not the read-back; placeholders in square brackets and a blank line between field lines in TEMPLATE.md; every calendar `start_at` named as a local date. Each board was run again in Node, empty and filled from `example.md` with today fixed at 2026-11-29, without errors; the reviewer had matched each output to its example, and the renewals board (the only one whose logic changed) was matched again line by line. Not yet run in a Glassy at that point; see the studio run below.

## Board pictures, 2026-11-29

The board, filled with the made-up data from `example.md`, was rendered in Chrome from a local file at 1280 px and 390 px wide and looked at; the pictures are in `assets/templates/` with checksums in `assets/MANIFEST.json`. This is the page on its own, not inside a Glassy canvas frame.

## Studio run, 2026-11-29 (Glassy 2.67.4, a test Glassy, agent "Claude", made-up data, cleaned up after)

**PASS WITH NOTES.** Run end to end from `prompt.md` with the data in `example.md`. Every write said `place: "shared"` (or `"own"` where the prompt asks), every board was accepted as a canvas with no warnings, every read-back matched what was sent, and every calendar step went proposal, confirm, then `glassy_get_schedule` read-back. The person's answers to Decisions questions cannot be played by an agent, so each review request was created, checked and withdrawn.

Fixed after the run: saved pages are named in **Learned from** without [[ ]] (bookmark links never resolve); a link written before its target existed is fixed by re-sending the earlier note; the triple-bracket placeholder is gone.
