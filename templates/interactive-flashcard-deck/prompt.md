# Prompt: Interactive flashcard deck

Give this to your agent pointing strictly to your own class notes or lecture pages. It builds a
self-contained interactive flip-card deck with category filters, shuffle, and a direction toggle.

---

## Goal

Turn one unit of my own notes into an **Active-recall deck** note and an interactive
**Interactive flashcard deck** board.

## What you may read

- Only the notes, documents, or textbook outlines I explicitly name or tag
  `interactive-flashcard-deck`.

## What you may write, and where

1. Check `glassy_list_notes` (`tag: "interactive-flashcard-deck"`) to avoid duplicate decks.
2. Create **Active-recall deck — `<Unit>`** from [TEMPLATE.md](TEMPLATE.md)
   (`tags: ["interactive-flashcard-deck"]`).
3. Create the Canvas board from [board.html](board.html) populating `timeline` and `cards`
   (`8–16` cards max per unit so rounds stay short).
4. Verify every card answer matches my source note — flag anything uncertain instead of inventing
   facts.
5. Remind me honestly that this board uses **chosen review loops**, not an automated
   spaced-repetition algorithm.
6. Give me the address of the board's full view, `/#/canvas/<id>`, where it fills my window.

## What you never do

- Never pull answers from unverified memory when my source note says something different.
- Never add streak counters, guilt alerts, or countdown penalties.
- Never publish or share the deck outside my workspace unless I explicitly ask.
