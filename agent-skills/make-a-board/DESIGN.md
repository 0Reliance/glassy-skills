# Designing a board

A plain board gets opened once. Aim for one the person would show a friend.

## Decide these five things before any code

1. **The question,** in the person's words.
2. **The headline.** A sentence that already answers it: "One tile quote is holding up the whole
   kitchen." Not "Kitchen dashboard".
3. **The picture.** One drawn thing that carries the answer (see below).
4. **The press.** One thing to do that shows something you can't see without it.
5. **What you leave out.** If it doesn't help answer the question, it stays in the notes.

## The picture carries the answer

Look for something from the subject's own world that behaves like the data. Then let the data drive it.

| Subject | Picture | What the data does |
|---|---|---|
| A morning report | A house at night | Each report lights a room, and the sun rises |
| A trip | A tile mural from that city | Each finished job paints a tile |
| Jobs that wait for each other | A line of dominoes | A delay knocks over each job without enough spare days to absorb it |
| All your notes | A sea chart | Topics are islands, and forgotten notes float in bottles |
| A family's week | The fridge door | Papers, magnets, and a face for each person |
| A team | Trading cards | The back of each card holds the work |

Test it: take the picture away. If the board says just as much without it, the picture is decoration. Find
another one.

Things that are not a picture: a row of number tiles, a grid of same-size cards, a gradient, an icon beside
each heading. They are what every dashboard looks like, so nobody remembers them.

## Give it its own look

- **Take the colors from the subject.** Lisbon gives you tile blue, white and tram yellow. Pick two or
  three strong ones and use them over large areas.
- **One bold typeface choice for the headline,** plain text for the rest. Name fonts that come with
  computers and phones, and end each list with `serif` or `sans-serif`.
- **Draw with shapes.** Inline SVG gives you rooms, trams, faces and boats in a few lines each. Flat
  color and thick lines look better than fine detail. Avoid emoji as artwork; they change on every device.
- **Make one thing very big.** The number, the house, the map. Everything else is quiet beside it.
- Two boards for the same person should not look like a set, unless they ask for one.

## Make it easy to read

- Body text 16 pixels or more. Labels 14 or more. Check the smallest text on a phone, inside drawings too.
- Dark text on light, or light on dark. Text over a drawing needs a solid patch behind it.
- Color never says it alone. "Needs you" has a color **and** a mark **and** words.
- Short sentences, in the words the notes use.

## The press

One is enough. Good ones: play the morning, find what I forgot, slide the delay, show one person, turn
the card over. It should answer the next question the person would ask.

- The board makes sense before anything is pressed.
- It works with a finger and with the keyboard (`button`, visible focus, Enter and Space).
- Motion shows what changed, then stops. Respect `prefers-reduced-motion`.

## Say where it came from

Every board ends with one line: who wrote it, when, and from what. "Written by Claude on 3 December at
6:40, from six notes." Each claim that matters links to its note. If a figure is a guess, say whose.

## Nothing yet, and too much

- With no data, the board says what to write first.
- With too much, show what matters for the question and link to the rest. Say how many you left out.

## Before you show it

Design for the full view first: that is where a board is seen on a computer. Look at it at 1320 by 735 (a
laptop), 2440 by 1140 (a large monitor), 1015 by 710 (a small window) and 390 wide (a phone).

- [ ] The first thing you see answers the question.
- [ ] At the three larger sizes, the headline, the whole drawing and the press fit without scrolling. If they
      don't, shorten the headline and move the extra facts behind the press.
- [ ] On the large monitor the drawing and the words have grown, and no line of text runs across the drawing.
- [ ] Nothing overlaps, runs off the edge, or leaves a large empty area.
- [ ] The smallest text is easy to read on a phone.
- [ ] Every number in the headline, the summary and the drawing is counted again from the data, including
      how many things sit in one place or belong to one person.
- [ ] Every press works, and each thing can be put back.
- [ ] A long title and an empty list don't break it.
- [ ] Every number matches its note.
- [ ] The source line has today's date.
- [ ] You would send this to someone.
