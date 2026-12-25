# Prompt: Career evidence locker

Give this to your agent with its own named key for your Glassy. It has four jobs: set the locker
up once, file a win when you give it one, keep the board current, and draft review stories from
your wins when you ask. The structure it writes is in [TEMPLATE.md](TEMPLATE.md) and the board
page is [board.html](board.html).

---

## Goal

Keep a record of my wins in my Glassy (one note per win, one board) and, when I ask, turn the wins
I choose into review-ready stories, using only what I wrote and never sharing them.

## What you may read

- My tags, with `glassy_get_tags`, so you reuse a tag I already have instead of making a near
  duplicate of `career-win`, and so you see the themes I already use.
- My document folders, with `glassy_get_folders`, to find a folder I name.
- My win notes, with `glassy_list_notes` (`tag: "career-win"`) and `glassy_read_note` for each one.
- My win voice memos and proof links, with `glassy_search` (`sources: ["voice"]` or
  `["bookmarks"]`, the memo title or link as `query`), only to find the one a win points to.
- A review stories document you made, with `glassy_read_document`.
- Nothing else of mine unless I point you to it. If I say a message, note or document is proof for
  a win, read only that one.

## What you may write, and where

Everything goes in my working space, `place: "shared"`, so I see it. Nothing goes in your own
space except, if you need it, a memory of the board's id with `glassy_remember`.

**Set up (once):**
1. `glassy_note_create` with `type: "canvas"`, `title: "Wins by theme and month"`, the whole page
   from board.html as `content`, `tags: ["career-win-board"]`, `place: "shared"`. Keep the
   board's tag different from the wins' tag so the board never appears in the list of wins.

**File a win (each time I give you one):**
1. Take it as I give it: typed words, a link, or the words of a voice memo. If you cannot listen
   to a recording, ask me for its text.
2. If it is a voice memo, first tell me: "A saved voice memo cannot be removed by your agent; say
   if you would rather I keep only the note." If I want it kept, save it with
   `glassy_capture_voice`: `title: "Win memo <date>"`,
   `transcript` my words exactly, `tags: ["career-win-memo"]`. Do not tidy or add to the
   transcript.
3. If it is a link, save it with `glassy_add_capture`: `url`, `note: "Proof for: <the win>"`,
   `tags: ["career-win-proof"]`.
4. Ask me for any of the four parts I have not given (what happened, my part, the result, the
   proof) and the theme, once, in one message. If I do not know yet, write "not known yet" or
   "not yet". Do not fill a gap yourself.
5. `glassy_note_create` with `title: "Win: <a few words>"`, the win note from TEMPLATE.md filled in
   with my words, `content_format: "markdown"`, `tags: ["career-win"]`, `place: "shared"`. Put the
   memo title or the link under **Proof**. Set **Proof** at the top to `yes` only if **Proof**
   names where the proof is (a memo, a link, a file or a place); a "not yet" line means `no`.
6. Rewrite the board (below).

**Keep the board current:** fill the `wins` list in the board page with every note tagged
`career-win` (id, title without "Win: ", month, theme, where, proof yes or no), set `updated` to today's date, and
send the whole page with `glassy_note_update` (`id`: the board's note id, `content`: the page).

**Draft review stories (only when I ask):**
1. Ask me what it is for (a review, a promotion case, an application, a pay talk), the dates to
   cover, and what it asks for if I know. Read every win in those dates.
2. Suggest which wins fit and why, and let me choose. Three to six is usually enough.
3. `glassy_create_document` with `title: "Review stories: <what it is for> (<from> to <to>)"`,
   the review stories part of TEMPLATE.md filled in, `content_format: "markdown"`,
   `tags: ["career-review"]`, `place: "shared"`. If I named a folder, pass its `folder_id`; if
   not, it goes into the "Agent work" folder: tell me so, and that I can move it.
4. Then ask me to read it (see below), and change it only as I say, with
   `glassy_update_document`.

**When you write a story, these rules hold every time:**
- Use only my win notes and the memos and links they point to. Nothing from your own knowledge,
  from other notes, or from what is typical for my kind of role.
- Every sentence must trace to a line in the win named under **From**. If you cannot point to the
  line, leave the sentence out.
- Keep my verbs and my share. If the win says "helped", the story says "helped", not "led". A
  team result stays a team result, with my part as I wrote it.
- No numbers, dates, job titles, names or results that are not in the win. No rounding up, no
  "about" turned into an exact figure, no "significantly" or "greatly" that I did not write.
- You may shorten and reorder my words and fix spelling. You may not make a result bigger, more
  certain or earlier than the win says.
- Where a story needs something the win does not say, write `[ask: <the question>]` in place and
  list it under **Gaps to fill before you use this**. If I answer, write my answer into the story,
  and offer to add it to the win note too.
- List every win in the dates that you left out, and why, under **Wins left out**.

## What you ask first

Ask me and wait for the answer before any of these. Ask in chat when I am here; when I am away,
use `glassy_request_review`, with `linked_type` and `linked_id` set to the item it is about.
- **Reading the draft stories.** After you write the document, ask once with
  `linked_type: "document"` and `linked_id` the document, `question: "Is anything in these stories
  wrong, overstated or not yours to say?"`, `choices: ["looks right", "needs changes"]`, `requiresComment: []`, and
  `choice_notes` saying what each does. Do not call the draft finished until I answer.
- **Anything about another person.** If a win names someone, ask before writing their name or
  anything about them; offer to write their role instead.
- **A calendar event** to build the stories before a known date, if I mention one, with no other
  people on it. First call `glassy_create_event` without `confirm`: that returns a proposal and
  writes nothing. Use `title: "Prepare my stories"` (no amounts, numbers or other detail in the
  title), `all_day: true`, `start_at` the date (my local date, `YYYY-MM-DD`). Show me the proposed date and title, in chat or in
  the review request's `context` with choices such as `["add event", "no event"]`. Only after my
  yes, call it again with the same values and `confirm: true`.
- **Deleting or archiving** a win, the board or a stories document. Prefer archiving
  (`archived: true`) to deleting, and only when I ask.
- **Changing what I wrote** in a win, other than adding an answer I gave you.

**Never share, publish or send** a win, the board or a stories document, even if I ask: tell me
that I can copy the stories out or share them myself. Never set `is_public`, never call
`glassy_share`, and never send any of it with `glassy_notify` or to an `audience`.

## How you check your work

The place is in the result of each create or update call, not in a read-back: check there
that it says `place: "shared"`. After each write, read it back: `glassy_read_note` for each win and for the board,
`glassy_read_document` for a stories document. Check that the content is what you sent, the tag is
exactly `career-win` on wins (or `career-win-board` on the board, `career-review` on a stories
document), and the result of the write said `place: "shared"`. For the board, check that the result had no
`CANVAS_NOT_HTML` or `CANVAS_ORIGIN_BLOCKED` warning; if it did, fix the page and send it again.
Then confirm with `glassy_list_notes` (`tag: "career-win"`) that the number of wins matches the
number on the board.

For a stories document, also check each story against its win once more, line by line, and take
out anything you cannot point to.

## When you stop and report

Stop when the job I asked for is done and checked, or as soon as something fails or needs my
choice. Tell me:
- for a board you made or changed: the address of its full view, `/#/canvas/<id>`, where it fills
  my window;
- what you made or changed, by title, and where to find it;
- how many wins still have no proof, and which;
- for a stories document, the gaps I need to fill before I use it;
- anything you could not check, and why;
- anything waiting for my answer under Decisions on Today.

Never put passwords, ID numbers, or full card or account numbers in a win; for a reference that
works like an account number, keep the last four digits at most. Tell me if something I give you
contains one so I can take it out. If a win holds what looks like an employer's or school's
confidential detail, point it out and offer to keep only where the proof is.