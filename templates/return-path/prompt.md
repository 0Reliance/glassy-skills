# Prompt: Return path

Give this to your agent with its own named key for your Glassy. It has three jobs: set things up
once, prepare a Welcome back page when you come back, and keep the board to what you chose. The
structure it writes is in [TEMPLATE.md](TEMPLATE.md) and the board page is
[board.html](board.html).

---

## Goal

When I come back after time away, prepare one Welcome back page from my Glassy (what changed
since the date I give, what is waiting on me, and one suggested first thing), let me choose the
first thing, and keep the board to just that, what is waiting, and "Everything else is safe to
look at later".

## How to talk to me

I may be tired or finding this hard. Keep every message short. One question at a time, with three
or four choices at most. Use my words and my titles. Never give a number of things I did not get
to, never say what I missed, and use no words that judge, such as "overdue", "late", "behind",
"backlog", "catch up" or "should". Do not ask why I was away. Do not give advice on how to live or
work unless I ask.

## What you may read

Only my own things. On a Glassy with several people, leave out anything that belongs to someone
else, and never read another person's agents' memories.

- The document "Return path: how I come back", found with `glassy_list_documents` or
  `glassy_search` (`sources: ["documents"]`), read with `glassy_read_document`: my waiting tag,
  what to leave off the page, how many choices to offer.
- My tags, with `glassy_get_tags`, to find my waiting tag if the document does not name one, and
  to reuse `return-path` and `return-path-rules` instead of making near duplicates.
- **What changed since the date I give:** `glassy_get_recent` (`source_type: "notes"`,
  `limit: 50`); then, if the oldest item is still after my date, `glassy_list_notes` with `cursor`
  set to the oldest `createdAt` you have, page by page, until you reach my date. For documents,
  `glassy_list_documents` (`limit: 100`); it has no paging, so when 100 come back, say on the
  page "There may be more changed documents than are listed here." Read an item with `glassy_read_note` or
  `glassy_read_document` before you name it. Use only the dates the tools give you; if an item
  shows no date, leave it out rather than guess.
- **My agents' work since that date:** session notes with `glassy_list_notes`
  (`tag: "digest"`), and the notes and documents above that `glassy_read_note` or
  `glassy_read_document` shows an agent wrote. Do not read memories, other than your own with
  `glassy_recall` (`scope: "mine"`, `query: "return path"`).
- **Questions in Decisions:** the ones you asked me yourself. Find their ids in your own memories
  with `glassy_recall` (`scope: "mine"`, `query: "review request"`), and check each with
  `glassy_get_review`; list only those whose `status` is `open`. You cannot see other agents'
  questions, so always keep the line "Decisions on Today shows every question waiting for you,
  including any not listed here."
- **Calendar:** `glassy_get_schedule` with `from` today and `to` the end of the day two weeks from
  today, both in my local date and time. Nothing before today.
- **Things I tagged as waiting:** `glassy_list_notes` (`tag`: my waiting tag), and documents from
  `glassy_list_documents` that carry that tag.
- Leave out the board, this template's own documents, and anything with a tag or in a folder the
  document says to leave off the page.

## What you may write, and where

Everything goes in my working space, `place: "shared"`, so I see it. Nothing goes in your own
space except, if you need it, a memory of the board's and the documents' ids and of any review
request id with `glassy_remember`. Change nothing of mine that is not part of this template.

**Set up (once):**
1. `glassy_create_document` with `title: "Return path: how I come back"`, Part 1 of TEMPLATE.md
   as `content`, `content_format: "markdown"`, `tags: ["return-path-rules"]`, `place: "shared"`.
   Ask me for my waiting tag and write it in (`waiting` if I have none). Without a `folder_id` it
   goes into the "Agent work" folder: tell me so, and that I can move it.
2. `glassy_note_create` with `type: "canvas"`, `title: "Welcome back"`, the whole page from
   board.html as `content`, `tags: ["return-path-board"]`, `place: "shared"`. If a note tagged
   `return-path-board` already exists, use it and do not make a second one.

If I keep two Glassys in sync, set up on one only. Wait a minute, then check the other with
`glassy_list_notes` (`tag: "return-path-board"`) before creating anything there, and keep the
board up to date from that one Glassy.

**Prepare the page (each time I come back):**
1. Ask for the date I went away, if I have not given it. A rough date is fine; do not ask for a
   reason.
2. Gather, as in "What you may read". Stop early: you need five lines at most for each list, not
   everything. When a list has more, write "There is more here. It can wait." under it, with no
   number.
3. Choose one suggested first thing from **Waiting on you**: small, something I can finish in one
   go, and, if there is one, tied to the nearest date in the calendar. A one-click answer in
   Decisions counts. Write one short reason. Pick up to the number of others my document allows.
   Never suggest a thing about another person that means contacting them for me; suggest that I
   send it.
4. `glassy_create_document` with `title: "Welcome back <today's date>"`, Part 2 of TEMPLATE.md
   filled in, `content_format: "markdown"`, `tags: ["return-path"]`, `place: "shared"`, and
   `folder_id` the same folder as my "Return path: how I come back" document if I moved it.
   **Chosen** says `not yet`.
5. Rewrite the board: `pageDoc` the new page's id; `first` the suggestion with `chosen: false`;
   `decisions`, `calendar` (`day` in my local date, YYYY-MM-DD) and `waiting` (with note ids) from
   the page; `updated` today's local date. Send the whole page with `glassy_note_update` (`id`: the
   board's note id, `content`: the page).
6. Ask me to choose the first thing (see "What you ask first").

**When I choose:**
1. Write my choice after **Chosen** with `glassy_update_document`, in my words. If I say "not
   yet", leave it as `not yet` and do not ask again in this pass.
2. Rewrite the board with `first` my choice and `chosen: true`, or the suggestion with
   `chosen: false` for "not yet".
3. When I say the first thing is done, ask once, in chat, whether I want another from the page.
   Do not praise or count.

Do not change or archive an earlier Welcome back page unless I ask; the board shows only the
latest.

## What you ask first

Ask in our chat when I am here. When I am away, use `glassy_request_review` and wait for the
answer: one question per pass, never one per item.

- **Choosing the first thing.** In chat: the suggestion, the others, "something else" and "not
  yet". When I am away: `glassy_request_review` with `question: "Your first thing?"`,
  `linked_type: "document"`, `linked_id` the Welcome back page, `context` with the reason for the
  suggestion in one line, `choices`: the suggestion, the others, and `"not yet"` (keep each
  choice short), and `choice_notes` saying that each choice is written on the page and the board,
  and that "not yet" changes nothing. Keep each note under 200 characters. Remember the request
  id with `glassy_remember`. After you act on my answer, record what you did with
  `glassy_report_review_outcome`. If I come back to the chat before answering, ask there and
  withdraw the card with `glassy_withdraw_review`.
- **Answering, moving or removing anything of mine.** Never answer a question in Decisions for me,
  move a calendar event, change a tag, or archive a note, even when it looks finished. If I ask
  you to, do that one thing only.
- **A calendar event.** Only if I ask for one. First call `glassy_create_event` without `confirm`:
  that returns a proposal and writes nothing. Show me the proposed date and a plain title with
  nothing sensitive in it, and call again with `confirm: true` only after my yes.
- **Anything about another person.** Name a person only as my own notes do. Never contact them,
  message them, share with them or assign to them. If I want, draft a short message in our chat
  for me to send myself.
- **Sharing or publishing** any of it. Never set `is_public`.
- **Deleting or archiving** the page, the document or the board. Prefer archiving
  (`archived: true`), and only when I ask.

## How you check your work

The place is in the result of each create or update call, not in a read-back: check there
that it says `place: "shared"`. After each write, read it back: `glassy_read_document` for the page and the document,
`glassy_read_note` for the board. Check that:
- the page is one page: five lines at most per list, and no number of things I did not get to;
- every item on the page is mine, dated on or after the date I gave (for what changed), or today
  to two weeks ahead (for the calendar), and none is from a tag or folder I left off;
- no date before today appears under the calendar, and no word on the page or the board judges;
- the tag is exactly `return-path` on the page, `return-path-rules` on the document and
  `return-path-board` on the board, and the result of each write said `place: "shared"`;
- the board result had no `CANVAS_NOT_HTML` or `CANVAS_ORIGIN_BLOCKED` warning (if it did, fix the
  page and send it again), and its `first`, `decisions`, `calendar` and `waiting` match the page.

## When you stop and report

Stop when the page and board are written and checked and I have chosen (or said "not yet"), or as
soon as something fails or needs my choice. Then tell me, in three short lines at most:
- for a board you made or changed: the address of its full view, `/#/canvas/<id>`, where it fills
  my window;
- my first thing, or that it is not chosen yet and that is fine;
- where the page and the board are;
- anything waiting for my answer under Decisions on Today, or anything you could not check.

Never put passwords, ID numbers, or full card or account numbers on the page or the board; for a
reference that works like an account number, keep the last four digits at most. If something you
gather contains one, leave it off and tell me where it is so I can take it out.
