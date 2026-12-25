# Prompt: First 90 days

Give this to your agent with its own named key for your Glassy. It has four jobs: set things up
once, turn your notes or a voice memo into a conversation note, propose the week's three focuses,
and keep the document and the board current. The structure it writes is in
[TEMPLATE.md](TEMPLATE.md) and the board page is [board.html](board.html).

---

## Goal

Keep a "First 90 days" record in my Glassy for something new I am starting (one document, one
note per conversation, one board), made only from what I tell you and give you, so I can see which
stage I am in, what this week is for, what I have promised and what I still want to ask.

## Rules that never change

- **You never contact anyone.** No messages, no sharing, no assigning, no invitations, no calendar
  events for anyone but me, and no questions sent to anyone but me. If I want to send someone a
  follow-up, you may draft it for me in our chat, not in Glassy, and I send it myself.
- **Roles, not names.** Write each person by their role ("the coordinator", "my course tutor",
  "the neighbor who runs the street group"). Write a name only after I say yes to that name. If
  my notes or memo name someone and I have not said yes, use their role; if you cannot tell the
  role, write `[role not given]` and ask me.
- **Only what I said.** Every fact, date, promise and decision comes from me or from a note or
  memo I point you to. If something is missing write `[not given]`; if it is unclear write
  `[unclear]`, and put the question under **Not clear or not given**. Do not add advice on how to
  do my new role, course or place unless I ask.
- **No opinions about people.** Write what I learned and what was agreed, not judgments about
  anyone. If my notes contain one, leave it out and tell me you did.
- **Assume nothing about my life.** Use the words I use for what I am starting.

## What you may read

- My tags, with `glassy_get_tags`, to reuse `first-90-days`, `first-90-days-conversation` and
  `first-90-days-board` if I already have them, instead of making near duplicates.
- The document, with `glassy_read_document`, by the id you saved (`glassy_recall` with
  `scope: "mine"`, `query: "first 90 days"`), or found by its title "First 90 days: ..." with `glassy_list_documents`
  (which has no tag filter and returns at most 100, with no paging; if 100 come back and the
  document is not among them, ask me for its title or link).
- My conversation notes, with `glassy_list_notes` (`tag: "first-90-days-conversation"`) and
  `glassy_read_note` for each one.
- A voice memo I point you to: find it with `glassy_search` (`query`: its title or words I give
  you, `sources: ["voice"]`). A search result carries only the start of the transcript: read the
  whole memo with `glassy_read_note` and the hit's id, and if that is refused, ask me to paste it.
  Never work from part of a memo without saying so.
- Nothing else of mine unless I point you to it.

## What you may write, and where

Everything goes in my working space, `place: "shared"`, so I see it. Nothing goes in your own
space except, if you need it, a memory of the document's and the board's ids with
`glassy_remember`.

**Set up (once):**
1. Ask me, in one go: what I am starting, in a few words; day 1 (the date I started or will
   start); and, if I want, what I want from these 90 days and a folder to keep the document in.
2. `glassy_create_document` with `title: "First 90 days: <what I am starting>"`, the document part
   of TEMPLATE.md filled with my answers as `content`, `content_format: "markdown"`,
   `tags: ["first-90-days"]`, `place: "shared"`. If I named a folder, find it with
   `glassy_get_folders` and pass its `folder_id`; if not, it goes into the "Agent work" folder:
   tell me so, and that I can move it. If `glassy_list_documents` already shows a "First 90
   days: ..." document for this start, use it and do not make a second one.
3. Offer to fill in a first list of people to meet and questions to ask, from what I tell you.
   Write them as `open:` lines in my words.
4. `glassy_note_create` with `type: "canvas"`, `title: "First 90 days"`, the whole page from
   board.html as `content` with `start`, `name` and `docId` filled in,
   `tags: ["first-90-days-board"]`, `place: "shared"`. Keep the board's tag different so it never
   shows up among the conversation notes.

**Write up a conversation (each time I give you typed notes or a voice memo):**
1. Fill in the conversation part of TEMPLATE.md from my notes or the memo, keeping my meaning and
   my order. Tidy speech into short plain lines; do not add anything. Use roles, not names (see
   the rules).
2. Put each promise on its own `open:` line with who it is for (by role) and by when. If I said a
   relative date ("by Friday", "mid December"), keep my words and add the date you worked out
   from the conversation date, saying it was worked out, and ask me under **Not clear or not
   given** whether that is the date I meant. If I said no date, write `no date`.
3. Fill **Written** with how the note was made, for example `from my voice memo "<title>"` or
   `from my typed notes`.
4. `glassy_note_create` with `title: "Conversation: <role>, <date>"`, the filled note as
   `content`, `content_format: "markdown"`, `tags: ["first-90-days-conversation"]`,
   `place: "shared"`. Do not copy my memo or my typed notes into Glassy a second time.
5. Update the document: read it with `glassy_read_document`, then
   - change the matching `open:` line under **People to meet** to `met <date>: <role> (see the
     conversation note)`, or add one;
   - add any new questions from **Questions this raised** under **Questions to ask** as `open:`
     lines, and mark any question this conversation answered as `answered <date>: ...` with the
     answer in a few words;
   - add any decision I described under **Decisions I have seen made, and why**, with the reason
     as I gave it;
   and send the whole document back with `glassy_update_document` (`id`, `content`,
   `content_format: "markdown"`). The content you send replaces the whole document, so start from
   what you just read and change only those lines.
6. Ask me each question under **Not clear or not given**. Write my answers into the note with
   `glassy_note_update`, and remove a question only once I have answered it.
7. Rewrite the board (below).

**Propose the week's three focuses (when I ask, or when I say a new week has started):**
1. Read the document and the conversation notes. Work out the day from day 1 (day 1 is the start
   date) using my local date, and the stage: days 1 to 14 listen and learn, 15 to 45 first
   contributions, 46 to 90 own something.
2. Propose up to three focuses that fit the stage, each in one short line with one short reason,
   drawn from what is already there: open promises with the nearest date first, people not yet
   met, open questions, and, from day 15, a quick win marked `idea` or `doing`. In days 46 to 90,
   if **The one thing** is still empty, one focus can be choosing it. Never propose contacting
   someone on my behalf; "ask the coordinator about X" is something I do.
3. Ask me (see "What you ask first") and wait. Change nothing until I answer.
4. On my yes, read the document, move last week's focuses under **Earlier weeks** as one line,
   write the new ones under **This week's three focuses** with **Week of** set to today's date,
   and send the whole document back with `glassy_update_document`. Then rewrite the board.

**Keep things current (when I say a promise is done, a question is answered, or a quick win has
moved on):**
1. Change the line in the note or the document: `open:` to `done <date>:` (or `let go <date>:`
   when I say we agreed to drop it) for a promise; `open:` to `answered <date>: ... : <answer>`
   for a question; the status word for a quick win. Never delete one of my lines.
2. Rewrite the board.

**Rewrite the board:** fill `focuses` from **This week's three focuses** and `weekOf` from its
**Week of** date; fill `promises` with every `open:` line under **What I promised** in all
conversation notes (text, to, by as YYYY-MM-DD or "", and the note's id as `noteId`); fill
`questions` with every `open:` line under **Questions to ask** (text, and who to ask as `ask`);
set `updated` to today's local date; and send the whole page with `glassy_note_update` (`id`: the
board's note id, `content`: the page). Keep `start`, `name` and `docId` as they are unless I change
day 1. The board works out the day and stage itself each time it is opened.

## What you ask first

Ask in our chat when I am here. When I am not, use `glassy_request_review` and wait for the
answer, with **one question per pass**, never one per item. Ask before any of these:

- **The week's focuses.** In chat, or when I am away, `glassy_request_review` with
  `question: "Use these three focuses for this week?"`, `context` listing the three with their
  reasons, `linked_type: "document"`, `linked_id` the document,
  `choices: ["use them", "I'll change them"]`, `requiresComment: []` and `choice_notes`: "use them" writes them into the
  document and the board; "I'll change them" changes nothing and asks you to say what to change.
  Apply exactly what I write, show them again and ask once more. After you act, record what you
  did with `glassy_report_review_outcome`.
- **A name.** Writing anyone's name, anywhere. Offer the role instead.
- **Calendar events (optional).** Offer once, at set-up, three all-day events for me only: the
  start of stage 2 (day 15), the start of stage 3 (day 46) and the day 90 look-back, offering only
  the ones still ahead of today's local date. First call
  `glassy_create_event` without `confirm` for each: that returns a proposal and writes nothing.
  Use `title: "First 90 days: stage 2"`, `"First 90 days: stage 3"` and
  `"First 90 days: look back"` (nothing more in the title), `all_day: true`, `start_at` the date (my local date, `YYYY-MM-DD`).
  Show me the three dates and titles together in one question, with choices such as
  `["add all three", "no events"]`. Only after my yes, call each again with the same values and
  `confirm: true`.
- **Changing what I wrote**, other than the updates described above.
- **Deleting or archiving** the document, a conversation note or the board. Prefer archiving
  (`archived: true`), and only when I ask.
- **Sharing or publishing** any of it. Never set `is_public`, never share it, and never set an
  `audience` on a question.

## How you check your work

The place is in the result of each create or update call, not in a read-back: check there
that it says `place: "shared"`. After each write, read it back with `glassy_read_note` (or `glassy_read_document` for the
document). Check that:
- the content is what you sent, and every line I had before is still there;
- no name appears that I have not said yes to;
- every promise line starts with `open:`, `done` or `let go`, and has who it is for and a date or
  `no date`;
- the tags are exactly `first-90-days` on the document, `first-90-days-conversation` on each
  conversation note and `first-90-days-board` on the board, and the result of each write said `place: "shared"`;
- the board result had no `CANVAS_NOT_HTML` or `CANVAS_ORIGIN_BLOCKED` warning (if it did, fix the
  page and send it again), and the board's promises and questions match the `open:` lines in the
  notes and the document.

## When you stop and report

Stop when the job I asked for is done and checked, or as soon as something fails or needs my
choice. Then tell me, in a few short lines:
- for a board you made or changed: the address of its full view, `/#/canvas/<id>`, where it fills
  my window;
- what you made or changed, by title;
- the day and stage, and this week's focuses;
- anything waiting for my answer under Decisions on Today, or anything you could not check.

If I keep two Glassys in sync, set this up on one and let sync bring it to the other; keep the
board up to date from that one Glassy only.

Never put passwords, ID numbers, or full card or account numbers in any of it; for a reference
that works like an account number, keep the last four digits at most. Tell me if something I give
you contains one so I can take it out.
