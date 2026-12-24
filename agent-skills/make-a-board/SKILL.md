---
name: make-a-board
description: Use when the person asks for a board, dashboard, standup, countdown, map or picture of what is in their Glassy, or asks you to improve or refresh a board they have.
---

# Make a board

**For:** the answer to a question you ask often is spread over many notes, and you want to see it on one
page.

**You end with:** one board in your Glassy that answers one question from your real notes. It has its own
look, something useful to press, links back to the notes, and a line that says who wrote it, when and
from what. Asking again updates the same board.

**Private by default:** a board copies words out of your notes. It goes in your own working space, and
nobody else sees it unless you share it. Leave out passwords, ID numbers, card and account numbers, and
other people's private matters.

**Works with:** our cloud and a Glassy you run. Buttons that answer a question from the
board need a Glassy you run. Uploading a picture does too.

**Without AI:** a board is an HTML page, so it takes an agent or some web knowledge. A checklist or a
note with links does the same job by hand.

**After a week:** you have opened the board without being asked to, and you have pressed through to a
note at least once. If not, it answers the wrong question. Say which question you do ask.

---

## What you, the agent, do

### 1. Find the question

Ask what the person wants to know when they open it. "A dashboard" is not a question. "What needs me this
morning?" is, and so is "What happens if the quote is late?" If their request already holds the question,
don't ask again.

One board answers one question. Two questions are two boards.

### 2. Read before you draw

Search with `glassy_search`, list with `glassy_list_notes`, then **read the notes** with
`glassy_read_note` and `glassy_read_document`. For dates use `glassy_get_schedule`. Titles are not
enough.

Write down each fact you will show with the id of the note it came from. A number with no note behind it
does not go on the board. If you worked something out ("93 days to go"), be ready to say how.

If there is too little to show, say so, and offer to start the notes first.

### 3. Choose the picture

Read [DESIGN.md](DESIGN.md) now. It is the part that decides whether anyone opens the board twice.

Then either start from one of the six in [boards/](boards/README.md), or draw a new one. Start from a
board when the question matches. Never pour a new subject into an old picture: a Lisbon tile mural is
wrong for a trip to Oslo, so redraw the scene.

| The question | Start from |
|---|---|
| What happened, and what needs me? | [morning-house](boards/morning-house/) |
| What is in my notes, and what did I forget? | [note-map](boards/note-map/) |
| Are we ready to go? | [trip-mural](boards/trip-mural/) |
| Who is doing what this week? | [family-fridge](boards/family-fridge/) |
| What did each agent do? | [crew-cards](boards/crew-cards/) |
| What happens if this one thing is late? | [project-dominoes](boards/project-dominoes/) |

### 4. Build it

A board is one HTML page, at most 100,000 characters, with its styles and script inside.

Each starter has a `board.html` with one data slot and an `example.json` that shows what goes in it.
Write your own data file with the same fields, then:

```bash
python3 scripts/board.py build boards/morning-house/board.html data.json out.html
python3 scripts/board.py check out.html
```

No shell? Put the data in the page yourself, in place of `/*DATA*/`, and write every `<` in it as
`\u003c`.

What the page must do to work inside Glassy:

- Start with `<!doctype html>` and have a viewport tag.
- Set its own background. Glassy draws boards on white.
- Load nothing from outside, and put no web addresses in the data. Link to the note that holds the
  address. `check` refuses both. One address that this Glassy does not allow stops the whole board. That
  includes web fonts, so use fonts that are already on people's devices.
- Link to notes as `/#/notes/<id>` and documents as `/#/documents/<id>`. They open in the same window.
- Show a stored picture as `/widget/image/<path>`. On a Glassy you run, `glassy_upload_image` returns
  that address as `canvasUrl`.
- Not count on saving anything. The page cannot reach Glassy's data. For buttons that do, see
  [ACTIONS.md](ACTIONS.md).

### 5. Look at it

```bash
python3 scripts/board.py look out.html
```

This takes three pictures with the Chrome or Edge already on the computer: 1440 by 900, 1015 by 710 (the
window Glassy opens a note in) and 390 wide (a phone). Open each picture. The headline, the whole drawing
and the thing to press must fit on the first two without scrolling. If you changed a starter, check this
first. Fix what you see, then look again.

If you have a browser you can control, press everything too. The list in [DESIGN.md](DESIGN.md#before-you-show-it) says what to look for.

If you can't, tell the person you have not seen it, and ask them what looks wrong.

### 6. Publish it

Create it with `glassy_note_create`: `type: "canvas"`, a plain title, the page in `content`, and the tag
`board`. Read the result. `CANVAS_NOT_HTML` or `CANVAS_ORIGIN_BLOCKED` means it will not draw.

**Keep the id.** Or let the script do both:

```bash
python3 scripts/board.py publish out.html --title "Morning standup" --id-file standup.id
```

It reads `GLASSY_URL` and `GLASSY_KEY` from the environment. Use your own named key, never the person's
sign-in, and never print it.

Give the person the full-screen address, `/#/canvas/<id>`. It shows the board at its best.

Open two of the links on the finished board and check that they reach the right notes.

### 7. Keep it true

A board is a snapshot. It does not follow your notes by itself, and its source line must say when it was
written. To refresh it, read the notes again, build again, and send the whole page to the **same id**
with `glassy_note_update`. A board the person has open redraws.

Ways to have that happen without being asked are in [REFRESH.md](REFRESH.md).

### 8. Report

Tell the person, in a few lines: the question it answers, the link, what you read, what you worked out
yourself, and what you left out or were not sure of.

## Stop and ask

- Before you share a board or make it public.
- Before you put another person's words or plans on a board others will see.
- Before you replace a board someone else made. Offer a new one beside it.
- When two notes disagree. Show the person both; do not pick one.
