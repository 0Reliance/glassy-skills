# Self-reliance templates: the format

A **template** is a ready structure a person keeps in their Glassy: a few notes, a document, and
usually a board, with a filled example and the prompt an agent uses to build it. Workflow cards
say how to do a loop; a template is the thing you keep using afterwards.

Templates help a person organize their own information and questions. They never give medical,
legal or financial advice, never assume a kind of family or group, and are private unless the
person chooses otherwise.

## Folder

```
templates/<slug>/
  README.md     what it is for, who it helps, what is inside, how to know it works after a week
  TEMPLATE.md   the structure: each note and document, with headings and prompts to fill in
  board.html    the board, one self-contained HTML page (optional)
  example.md    the same structure filled with neutral, clearly made-up data
  prompt.md     the exact prompt an agent uses to build it in the person's Glassy
  TESTED.md     what was run, on which Glassy version, and what was not
```

## How it gets into a Glassy (read from glassy v2.67.4)

| Route | How | Use it when | Limits |
|---|---|---|---|
| **An agent builds it** (default) | `prompt.md` with the person's named key: `glassy_create_document`, `glassy_note_create` (type `canvas` for the board), tags, links | Almost always | Needs a connected agent. Writes are signed by the agent and indexed for search right away. Works on our cloud and on a Glassy you run. |
| **By hand** | Copy each section of `TEMPLATE.md` into a new note or document | No agent, or the person wants to type it themselves | The board needs an agent or a pasted HTML page. |
| **Import a Markdown zip** | Settings → Data and search → Import & export, a zip of `.md` files | Bringing the notes in at once | Notes only; no board, no document. |

The notes JSON import (`POST /api/notes/import`) keeps boards but does not index the imported
notes for search by meaning until a reindex runs, so templates do not use it as a route.

## Rules for a board

- One self-contained HTML page: inline CSS and inline script are allowed.
- No absolute URLs to outside sites: a URL not on the canvas allowlist stops the whole board rendering.
- A link into the person's Glassy (`/#/notes/<id>`, `/#/documents/<id>`) opens in place.
- A picture stored in Glassy uses `/widget/image/<path>` (self-host: `glassy_upload_image` returns it as `canvasUrl`).
- It is made for the full view, `/#/canvas/<id>`, where a board fills the person's window: about 1320 pixels
  wide on a laptop and 2440 on a large monitor. Columns follow the width, and a phone gets one column.
- On a large monitor the words grow too. Every template's board ends its styles with a rule such as
  `@media (min-width: 2000px) and (min-height: 1000px) { body { zoom: 1.5; } }`. An agent that writes a
  board from it keeps that rule.
- The agent hands over that address when the board is ready.
- The board reads well with no data yet and says what to add first.
- A board reads back with `contentFormat: "plaintext"`, even though the whole HTML page was sent
  and stored (seen on the studio, Glassy 2.67.4). That is not a failed write: compare the content
  with what was sent, and look for `CANVAS_NOT_HTML` or `CANVAS_ORIGIN_BLOCKED` in the write's
  result.
- The place (`place: "shared"`) is in the result of the create or update call. Reads do not
  return it, so a prompt checks it there.
- Calendar events take no tags. A test run tracks the events it made by id.
- `glassy_recall` needs a `query`, even with `scope: "mine"`. Name what you are looking for, for
  example the template's name.
- `glassy_request_review` makes any choice with "change", "reject" or "revise" in it need a typed
  comment, by default. Pass `requiresComment: []` unless the person must explain.
- A [[link]] to a saved page (bookmark) never resolves, and a link written before its target note
  existed stays unresolved until the note holding it is sent again.

## Before an agent replaces a text

`content` replaces the whole note, board or document. The prompt has the agent read the item first and
send the `version` it got as `base_version`, or use `append` to add to a document. If Glassy says the text
changed, nothing was saved: read again, then write. The steps are in
[helpers/artifact-read-back.md](../helpers/artifact-read-back.md).

## What every template must show

1. **For:** the situation, in one sentence. Not a type of person.
2. **You end with:** what exists in the Glassy afterwards.
3. **Private by default:** what is sensitive in it, and what not to put in (passwords, ID numbers, card numbers).
4. **Works with:** cloud and self-host, and which parts need a Glassy you run.
5. **Without AI:** the by-hand route always works.
6. **After a week:** the one check that shows it is working.
7. **Not advice:** for anything touching health, money or law, it organizes the person's own information and questions for a professional.

## Where it runs (every template, every place)

Templates are written once and work wherever Glassy does. Every template must hold to these, and
its `prompt.md` must follow them:

- **Our cloud and a Glassy you run, the same way.** A step that needs a Glassy you run (sharing
  with another person, the activity log, uploading a picture) is marked in "Works with", and the
  template still works without it.
- **A free cloud account:** at most 2 agent keys, 100 agent calls an hour, 10 questions waiting
  in Decisions and 15 new ones an hour (`glassy/shared/agentPolicy.json`). So an agent asks in
  chat when the person is there, and when they are away it asks **one question per pass**, never
  one per item.
- **Two Glassys kept in sync** (Cloud Sync, or the Zero Reliance Pair). Notes, documents, boards,
  calendar events, an agent's own memories and its questions travel; keys, notices, reminders,
  public status and plan limits stay on each Glassy. So: set a template up on one Glassy and let
  sync carry it (wait a minute, then check before creating anything on the other); give the agent
  the same name on both; let one Glassy keep each board up to date, because when both change the
  same item, the newest change wins.
- **A Glassy with several people.** Everything is private to the person unless they share it. An
  agent reads and quotes only what belongs to the person it works for.
- **Any computer or phone.** No step depends on an operating system: no file paths, shell
  commands or keyboard shortcuts in person-facing text. Boards fit a phone screen
  (`<meta name="viewport">` and a narrow-screen layout) and use the room on a large monitor.
- **Any agent that connects to Glassy.** No step depends on one AI company. How each app
  connects: https://docs.glassy.fyi/02-core-features/integrations/mcp-server/ . The template works
  with no agent at all.
