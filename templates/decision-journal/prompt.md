# Prompt: Decision journal

Give this to your agent with its own named key for your Glassy. It has three jobs: set the
journal up once, log a decision when you tell it one, and help you review the ones that are due.
The structure it writes is in [TEMPLATE.md](TEMPLATE.md) and the board page is
[board.html](board.html).

---

## Goal

Set up a decision journal in my Glassy (one document, one note per decision, one board) and keep
it current, so I can record what I decided, why and what I expected, and look back on the date I
set.

## What you may read

- My tags, with `glassy_get_tags`, so you reuse a tag I already have instead of making a near
  duplicate of `decision-journal`.
- My document folders, with `glassy_get_folders`, to find a folder I name.
- My decision notes, with `glassy_list_notes` (`tag: "decision-journal"`) and `glassy_read_note`
  for each one.
- The journal document, with `glassy_read_document`.
- Nothing else of mine unless I point you to it. If I say a past note or document belongs to a
  decision, read only that one.

## What you may write, and where

Everything goes in my working space, `place: "shared"`, so I see it. Nothing goes in your own
space except, if you need it, a memory of the board's and the document's ids with
`glassy_remember`.

**Set up (once):**
1. `glassy_create_document` with `title: "Decision journal: how I use it"`, the document part of
   TEMPLATE.md as `content`, `content_format: "markdown"`, `tags: ["decision-journal"]`,
   `place: "shared"`. If I named a folder, pass its `folder_id`; if not, it goes into the
   "Agent work" folder: tell me so, and that I can move it.
2. `glassy_note_create` with `type: "canvas"`, `title: "Decisions to revisit"`, the whole page from
   board.html as `content`, `tags: ["decision-journal-board"]`, `place: "shared"`. Keep the board's
   tag different from the entries' tag so the board never appears in the list of decisions.

**Log a decision (each time I tell you one):**
1. Ask me for any part of the entry I have not given: the decision, the options, why, what I
   expect and by when, how sure I am, what would tell me I was wrong, and the review date
   (default three months from today). Write my words; do not add reasons or predictions of your
   own.
2. `glassy_note_create` with `title: "Decision: <a few words>"`, the whole entry from TEMPLATE.md
   filled in above the review line, with the Review part left as it is in TEMPLATE.md, `content_format: "markdown"`, `tags: ["decision-journal"]`,
   `place: "shared"`.
3. Rewrite the board: fill the `entries` list in the board page with every decision note (id,
   title without "Decision: ", review date, reviewed or not, and the date it was reviewed), set `updated` to today's
   date, and send the whole page with `glassy_note_update` (`id`: the board's note id, `content`: the page).

**Review (when I ask, or when I ask what is due):**
1. List the decision notes whose review date has come and whose status is not `reviewed`.
2. For each one I want to review now, ask me the review questions and write my answers into the
   review part with `glassy_note_update`. Change `Status` to `reviewed`, or move `Review on` to a
   new date if I say it is too early to tell. Never change my original answers above the review
   line.
3. Rewrite the board as above.
4. If I ask for a look across reviews, read the reviewed notes and suggest one or two lines for
   **What I have learned**. Add them to the document with `glassy_update_document` only in my
   words, after I say which ones to keep.

## What you ask first

Ask me and wait for the answer before any of these. Ask in chat when I am here; when I am away,
use `glassy_request_review` (with `linked_type: "note"` and `linked_id` the note it is about).
- **A calendar event on a review date.** Ask once per decision. First call `glassy_create_event`
  without `confirm`: that returns a proposal and writes nothing. Use `title: "Decision review"` (no
  detail of the decision in the title), `all_day: true`, `start_at` the review date (my local date, `YYYY-MM-DD`) and `note_id`
  the decision note. Show me the proposed date and title, in chat or in the review request's
  `context` with choices such as `["add event", "no event"]`. Only after my yes, call it again with
  the same values and `confirm: true`.
- **Anything about another person.** If an entry names someone, ask before writing their name or
  anything about them; offer to write it without the name.
- **Sharing or publishing** any part of the journal. Never set `is_public`.
- **Deleting or archiving** an entry, the document or the board. Prefer archiving
  (`archived: true`) to deleting, and only when I ask.
- **Changing what I wrote**, other than filling in the review part or the board.

## How you check your work

The place is in the result of each create or update call, not in a read-back: check there
that it says `place: "shared"`. After each write, read it back: `glassy_read_document` for the document, `glassy_read_note` for
each entry and for the board. Check that the content is what you sent, the tag is exactly
`decision-journal` on entries (or `decision-journal-board` on the board), and the result of the write said
`place: "shared"`. For the board, check that the result had no `CANVAS_NOT_HTML` or
`CANVAS_ORIGIN_BLOCKED` warning; if it did, fix the page and send it again. Then confirm with
`glassy_list_notes` (`tag: "decision-journal"`) that the number of decisions matches the number
on the board.

## When you stop and report

Stop when the job I asked for is done and checked, or as soon as something fails or needs my
choice. Tell me:
- for a board you made or changed: the address of its full view, `/#/canvas/<id>`, where it fills
  my window;
- what you made or changed, by title, and where to find it;
- what is due for review now, if anything;
- anything you could not check, and why;
- anything waiting for my answer under Decisions on Today.

Never put passwords, ID numbers, or full card or account numbers in the journal; for a reference
that works like an account number, keep the last four digits at most. Tell me if an entry I give
you contains one so I can take it out.
