# Self-reliance templates: the format

A **template** is a ready structure a person keeps in their Glassy: a few notes, a document, and
usually a board, with a filled example and the prompt an agent uses to build it. Workflow cards
say how to do a loop; a template is the thing you keep using afterwards.

Templates help a person organise their own information and questions. They never give medical,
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
| **Import a Markdown zip** | Settings → Connections & data → Import & export, a zip of `.md` files | Bringing the notes in at once | Notes only; no board, no document. |

The notes JSON import (`POST /api/notes/import`) keeps boards but does not index the imported
notes for search by meaning until a reindex runs, so templates do not use it as a route.

## Rules for a board

- One self-contained HTML page: inline CSS and inline script are allowed.
- No absolute URLs to outside sites: a URL not on the canvas allowlist stops the whole board rendering.
- A link into the person's Glassy (`/#/notes/<id>`, `/#/documents/<id>`) opens in place.
- A picture stored in Glassy uses `/widget/image/<path>` (self-host: `glassy_upload_image` returns it as `canvasUrl`).
- The board reads well with no data yet and says what to add first.

## What every template must show

1. **For:** the situation, in one sentence. Not a type of person.
2. **You end with:** what exists in the Glassy afterwards.
3. **Private by default:** what is sensitive in it, and what not to put in (passwords, ID numbers, card numbers).
4. **Works with:** cloud and self-host, and which parts need a Glassy you run.
5. **Without AI:** the by-hand route always works.
6. **After a week:** the one check that shows it is working.
7. **Not advice:** for anything touching health, money or law, it organises the person's own information and questions for a professional.
