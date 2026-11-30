# Learn anything map

A place in your Glassy to teach yourself a new field (a language, a trade, a hobby, a subject for
work or school) one idea at a time, in your own words, and to see how the ideas connect, what you
know, what comes next and where the gaps are.

![The "Learning board" board, filled with made-up example data](../../assets/templates/learn-anything-map.webp)

*The board, with made-up example data. [On a phone](../../assets/templates/learn-anything-map-phone.webp).*

Part of the templates on Glassy Learn: [learn.glassy.fyi/templates](https://learn.glassy.fyi/templates).

**For:** you are teaching yourself a new field and want what you learn to add up to something you
can see, instead of a pile of pages you read once.

**You end with:**
- One note per idea you have learned, tagged `learn-idea`, in your own words, with a
  [[link]] to the related ideas, and the titles of the saved pages you learned it from.
- A document, **Map: [the field]**, with the field's main areas, what you know in each, the
  three ideas you want to learn next, and the questions you are stuck on.
- A board, **Learning board: [the field]**, showing how many ideas you have in each area, the
  three ideas to learn next, and the ideas that have no links yet, each linking to its note.
- When you ask for it, a short quiz in the chat, made only from your own idea notes.

## What is inside

| File | What it is |
|---|---|
| [TEMPLATE.md](TEMPLATE.md) | The idea note, the saved page, and the Map document, with every heading and the question under it |
| [example.md](example.md) | The same structure filled with a made-up start on learning Spanish |
| [board.html](board.html) | The board: one page showing areas, what is next and unlinked ideas, with nothing in it until you add an idea |
| [prompt.md](prompt.md) | What to give your agent so it sets this up, files ideas, points out gaps and quizzes you |
| [TESTED.md](TESTED.md) | What has and has not been tried |

## How it works

1. **Start the Map.** Write down the field and its main areas as you understand them today (four to
   eight is plenty; they will change). If you do not know the areas yet, start with one called
   *Not sorted yet*.
2. **Save where you learn from.** When a page, video or lesson teaches you something, save it to
   your bookmarks with a short title you will recognise (your agent can tag it `learn-source`).
3. **One note per idea.** After you learn something, write it in your own words, as if explaining
   it to a friend: what it is, an example, and how it connects. Add a [[link]] to any related idea
   and to the saved page you learned it from. A note that is three lines long is fine.
4. **Look at the gaps.** Glassy follows the [[links]] between your notes. Your agent uses that to
   tell you which ideas hold your map together, which ideas are not connected to anything yet, which
   areas are thin, and which ideas you linked to but have not written yet.
5. **Choose what is next.** Keep three ideas under **What is next** on the Map, and write down any
   question you are stuck on. When you learn one, it becomes a note and you pick another.
6. **Test yourself when you want to.** Ask your agent to quiz you. It asks only from your own idea
   notes, names the note each question comes from, and checks your answer against what that note
   says.

Writing an idea in your own words is the learning; copying a page in is not. If you cannot say it
simply yet, write what you do understand and put the rest on the Map as a question.

**Related workflows.** To meet your ideas again on a rhythm you choose, see
[Recall that comes back](../../skills/learning/recall-that-comes-back/SKILL.md). To turn your idea
notes into a small course for yourself or someone else, see
[A course from your notes](../../skills/learning/course-from-your-notes/SKILL.md).

## Private by default

Learning notes can show what you find hard, where you study, and your work or school. Everything
here stays in your own working space. On a Glassy with several people, nobody else sees these notes,
the Map or the board unless you share them yourself; your agent never shares or publishes them.
Write ideas in your own words and keep a link to where you learned them, rather than pasting in
whole pages, course handouts or paid material. Never put passwords, ID numbers, or full card or
account numbers in it; for a reference that works like an account number, keep the last four
digits at most.

**Not advice:** This organises your own information and questions. It is not medical, legal or
financial advice. If the field touches health, money or law, check what matters with a qualified
person.

## Works with

Our cloud and a Glassy you run, the same way. Nothing in this template needs a Glassy you run. The
link checks (central ideas, unlinked ideas) work on both, and they need an agent; without one, the
**No links yet** check is done by eye (see below).

## Without AI

1. Make a new document called **Map: [the field]** and paste in the Map part of
   [TEMPLATE.md](TEMPLATE.md).
2. For each idea, make a new note, paste in the idea part, write it in your own words and add the
   tag `learn-idea`. Type [[ ]] around the title of a related idea to link it.
3. Save the pages you learn from to your bookmarks with a short title, and write that title (without
   [[ ]]) under **Learned from** in the idea note. Links to saved pages do not join up the way links
   between notes do.
4. To see your ideas, filter your notes by the tag `learn-idea`. An idea with nothing under
   **Links** is not connected yet: find one idea it relates to and add a link.
5. To test yourself, read a note's title, say the idea out loud or write it down, then open the
   note and compare.
6. The board is the one part that needs an agent or a pasted page; the map works without it.

You can also bring several idea notes in at once as a zip of Markdown files from Settings →
Connections & data → Import & export. That brings in notes only: make the Map by hand, and check
that each imported note carries the `learn-idea` tag, adding it if not.

## After a week

You have a Map with at least two areas and three ideas under **What is next**, and at least three
idea notes tagged `learn-idea` in your own words, each with at least one [[link]] to another idea
or to a saved page.
