# Six boards to start from

Each folder has a `board.html` with one data slot, and an `example.json` with made-up data that shows the
usual fields. Build one to see it:

```bash
python3 scripts/board.py build boards/note-map/board.html boards/note-map/example.json look.html
```

Then open `look.html` in a browser. The example's links go nowhere until you use your own note ids.
`check` catches the example links and source line, not the example's facts, so replace every field.

Anything over a board's limit is dropped without a word. Choose what to keep, and say on the board how
many you left out.

## [Morning house](morning-house/)

![A house at sunrise, cut open to show five rooms, with three marked as needing an answer](../../../assets/boards/morning-house.webp)

**Answers:** what happened, and what needs me? **Press:** play the standup, or a room.
Up to five reports. `room` picks the drawing: `kitchen`, `travel`, `camp`, `books`, `mail` or `home`. Draw a
new room for a subject that isn't there.

## [Note map](note-map/)

![A sea chart with six islands named after topics, small houses on each, and bottles floating between them](../../../assets/boards/note-map.webp)

**Answers:** what is in my notes, and what did I forget? **Press:** find what I forgot.
Up to seven topics and five forgotten notes. Use tags for topics and real counts. An island draws at
most 22 houses. "Forgotten" means notes with no links in or out. `glassy_get_orphans` lists them, along
with documents, bookmarks and vault files, so keep only the notes.

## [Trip mural](trip-mural/)

![A blue and yellow tile mural of a tram in Lisbon, with four tiles not yet painted](../../../assets/boards/trip-mural.webp)

**Answers:** are we ready to go? **Press:** a tile, or show it finished.
Up to twelve jobs. The scene is Lisbon, so redraw `scene()` for anywhere else. `start` and `asOf`
(the day you counted from) go together, both written like `2027-03-06`. `badge` is the tram's number.

## [Family fridge](family-fridge/)

![A fridge door with a week's calendar, two lists, a child's drawing and a question, held up by magnets](../../../assets/boards/family-fridge.webp)

**Answers:** who is doing what this week? **Press:** a face. With a mouse, you can also push
the papers around.
Leave out the `art` paper unless you redraw it: the child's drawing is made up. On a Glassy you run, the question can be answered from the board. See [ACTIONS.md](../ACTIONS.md).

## [Crew cards](crew-cards/)

![Four trading cards with drawn characters: a builder, a runner, an owl and a person in a crown](../../../assets/boards/crew-cards.webp)

**Answers:** what did each agent do? **Press:** turn a card over.
Count what each one wrote, from the author on each note. `art` is `builder`, `runner`, `owl` or `boss`.

## [Project dominoes](project-dominoes/)

![Seven dominoes on green felt, six of them falling, with new dates under each](../../../assets/boards/project-dominoes.webp)

**Answers:** what happens if this one thing is late? **Press:** slide the delay.
Up to eight jobs that wait for each other, in order, each with a date. `spare` is how many days late the job
before it can be before this one moves. The first unfinished job doesn't need it. Ask the person for it,
and say on the board that it's their guess. `pic` is `quote`, `wall`, `dish`, `counter`, `tiles`,
`light`, `cook` or `person`.
