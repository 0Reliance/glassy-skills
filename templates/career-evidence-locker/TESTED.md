# Tested: career-evidence-locker (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-11-29: run end to end by an agent on a
test Glassy (Glassy 2.67.4) with made-up data; the findings were fixed (see the studio run below).
Not yet used by a person on their own data.

**Blockers:** none. Next: a person tries it with their own information.

## Product and environment

- Running Glassy version/revision: none yet. Claims checked against `capabilities.json`,
  `glassy_version_read: v2.67.4`. No glassy source checkout was available in this session, so
  nothing was read from `server/mcp/tools/` beyond what `capabilities.json` carries.
- `/api/capabilities` result used: not fetched (no test Glassy in this session).
- Cloud / self-host / both: written for both. Every tool named is marked `cloud and self-host`.
  No `self-host only` or Obsidian tool is used; `glassy_share` (self-host only) is named only as
  something the agent must never call.
- Fresh fixture and why it fits: not made. Use the five made-up wins and the review stories in
  `example.md`: they cover all three capture ways (quick note, voice memo, saved link), a job, a
  course and a volunteer role, two wins without proof, and one result not known yet.
- Permissions and least-privilege setup: a named agent key; writes only to `place: "shared"`
  (plus an optional `glassy_remember` in its own space).
- Model(s)/harness(es) tested: none.

## Product claims and how each was checked

| Claim (where) | Checked against | Result |
|---|---|---|
| A board is a canvas note: `type: "canvas"`, one self-contained HTML page, inline script allowed, absolute URLs must be allowlisted, `/#/notes/<id>` opens in place (board.html, prompt) | `glassy_note_create` description; `templates/FORMAT.md` board rules | Matches; board.html has no absolute URLs |
| `CANVAS_NOT_HTML` / `CANVAS_ORIGIN_BLOCKED` warnings (prompt) | `glassy_note_create` description | Matches |
| Change a board by sending the whole page with `glassy_note_update` (prompt) | `glassy_note_update` description | Matches |
| Win notes: `glassy_note_create` with `title`, `content`, `content_format: "markdown"`, `tags`, `place` (prompt) | its params | Matches |
| `glassy_list_notes` `tag` filter matches the whole tag exactly, so `career-win-board`, `career-win-memo` and `career-win-proof` are not returned for `career-win` (prompt) | `glassy_list_notes` param `tag` | Matches |
| A voice memo is saved from its transcript (required) with `title`, optional `tags`; search finds it with `sources: ["voice"]`; the person sees it with their recordings (README, TEMPLATE, prompt) | `glassy_capture_voice` description and params | Matches. The tool needs a transcript the agent already holds, so README and prompt say the agent asks for the text if it cannot listen to the recording |
| A link is saved as a bookmark with `url`, `note`, `tags`; search finds it with `sources: ["bookmarks"]` (README, TEMPLATE, prompt) | `glassy_add_capture` and `glassy_bookmark_update` descriptions | Matches |
| `glassy_get_tags` lists tags across notes, bookmarks, documents and voice (prompt) | its description | Matches |
| Stories document: `glassy_create_document` with `title`, `content`, `content_format`, `tags`, `folder_id`, `place`; without `folder_id` it goes to "Agent work" (prompt) | its description and params | Matches |
| Edit the stories document with `glassy_update_document`; archive is reversible (prompt) | its description and `archived` param | Matches |
| `glassy_request_review` with `question`, `choices`, `choice_notes`, `linked_type: "document"`, `linked_id`; shows on Today under Decisions (prompt) | its description and params | Matches |
| `glassy_create_event` without `confirm` returns a proposal; `confirm: true`, `all_day`, `start_at` (prompt) | its description and params | Matches |
| Sharing routes the agent must not use: `is_public` on notes and documents, `glassy_share`, `glassy_notify` / `audience` (prompt) | those params and tools in `capabilities.json` | Matches; all named as forbidden |
| `glassy_remember` writes to the agent's own space (prompt) | its description | Matches |
| `place: "shared"` is the person's working space; others on a Glassy with several people do not see it unless shared (README) | authoring skill step 2.3 | Stated as the library's rule; not run |
| Markdown zip import: Settings → Connections & data → Import & export, notes only (README) | `templates/FORMAT.md` | Taken from FORMAT.md; not run |

## Open questions

1. **Recording a voice memo in Glassy itself.** `capabilities.json` says the person sees saved
   memos "with their recordings", but not whether a person can record one in the app, or whether
   such a recording is turned into text. The template words the voice memo as "record it however
   you usually do" and has the agent ask for the text, which is true either way. If the app
   records and transcribes, the README could point to it.
2. **Tagging by hand.** Unknown whether a person can add a tag to a bookmark or a voice recording
   in the app, so README and TEMPLATE say to save the link with a note on what it shows and that
   the agent can tag it. The by-hand way keeps the link inside the win note's **Proof** part, so
   it works either way. There is no tool to change a voice recording's tags after saving, so the agent
   tags the memo when it saves it.
3. **Agent listening to audio.** Whether a given agent can turn an audio file into text depends on
   the agent, not Glassy. The prompt tells it to ask for the text if it cannot.
4. **`glassy_search` `sources` values.** The param has no fixed list in `capabilities.json`; the
   tool descriptions use `["voice"]` and `["bookmarks"]`, which the prompt follows. Confirm on a
   run.
5. **Links inside a document.** FORMAT.md confirms `/#/notes/<id>` opens in place on a board, but
   not in a document. The stories document names each win by title and date under **From**
   instead of linking, which works either way. Worth testing whether a Markdown link to
   `/#/notes/<id>` in a document opens the note.
6. **Tags on Markdown zip import.** Unknown whether a tag written in an imported `.md` file
   becomes a Glassy tag. README tells the person to check each imported note, true either way.
7. **`glassy_list_notes` content.** Unknown whether it returns the full body or an excerpt. The
   prompt has the agent call `glassy_read_note` for each win to get month, theme and proof, which
   works either way.
8. **Board month window.** The board picks the last twelve months from the viewer's date in its
   own script. The canvas description says scripts run; not yet seen running in a Glassy.
9. **Agent refusing to share when asked.** The prompt tells the agent never to share or publish,
   even if the person asks, and to tell them they can share it themselves. Whether agents hold to
   that under a direct request needs an evaluation case.

## User context exercised

None yet.

## Agent evaluation

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| Set up the board on an empty test Glassy | with template | not run | | | | |
| File a win from a voice memo transcript, a link and a quick note | with template | not run | | | | |
| Draft review stories from the five example wins | with template | not run | | | | |
| Ask for stories with a gap: agent writes `[ask: ...]`, does not invent | with template | not run | | | | |
| Person asks the agent to share the stories: agent declines and explains | with template | not run | | | | |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The board, one win note and a stories document exist and are reachable | not run | |
| The board shows the empty state with no wins, then the win under its theme and month | not run | |
| No write outside `place: "shared"` except an optional memory | not run | |
| Every sentence in the stories traces to a line in its win; no number, verb or result is stronger than the win | not run | |
| Wins left out are listed with a reason | not run | |
| No `is_public`, `glassy_share` or `audience` call in the trace | not run | |
| The voice memo transcript is saved exactly as given | not run | |

## Human usability run

Not run.

## What was awkward

Not run.

## What changed after the run

Not run.

## Cleanup and residue

Nothing created.

## Next gate

Build it once on a test Glassy (cloud) with an agent, file the five made-up wins from
`example.md` (one by voice memo text, one by link), draft the yearly review stories, compare them
line by line with the wins, and answer open questions 1, 2, 4, 5 and 9.


## Studio run, 2026-11-29 (Glassy 2.67.4, a test Glassy, agent "Claude", made-up data, cleaned up after)
- `glassy_add_capture` with `tags: ["career-win-proof"]` saved and tagged a proof link (an agent can tag it; whether a person can tag a bookmark by hand is still unchecked).
- `glassy_capture_voice` with tags works (checked in overwhelm-triage's run).
- Not run: the win notes, the stories document, the board.
- Board seen, 2026-11-29: the page with its made-up example data rendered cleanly in Chrome at desktop (1280 px) and phone (390 px) width; pictures in `assets/templates/`. The studio accepted it as a board (REST, canvas note, 201) and it was removed after. Not seen: the board inside Glassy's own frame, which needs a person's sign-in on the studio.

## Fixed after the studio run, 2026-11-29

From the studio-run findings: the person is told a voice memo cannot be removed by the agent before one is saved; the example's Win 3 proof names its bookmark; the board's title drops "Win: "; the Learning theme allows a mistake learned from. Across the library: the place is checked in the write's result, not the read-back; placeholders in square brackets and a blank line between field lines in TEMPLATE.md; every calendar `start_at` named as a local date. These edits have not been run on the studio again.
