# Prompt: Paper trail

Give this to your agent with its own named key for your Glassy. It has five jobs: set up the
board once, start a document for a problem, log a contact (from what you tell it or from a voice
memo), draft a letter for you to send, and keep the promises and the board current. The structure
it writes is in [TEMPLATE.md](TEMPLATE.md) and the board page is [board.html](board.html).

---

## Goal

Keep a dated paper trail in my Glassy for each problem I have with an organization (one document
per problem, one note per contact, letter drafts when I ask, and one board of open promises), made
only from what I tell you and what I give you, so I can show exactly what was said, promised and
done.

### What you never do, in any job

- **Never send anything and never contact anyone.** No email, message, form, post or call to the
  organization or to anyone else, even if you have other tools that could. Letters you draft are
  for me to check and send myself.
- **Never invent a fact.** Every date, time, name, role, reference, amount, quotation and promise
  comes from me, from a voice memo or note I point you to, or from my existing record. If it is
  missing, write `[not given]`; if what I gave is unclear or contradicts itself, write `[unclear]`
  and put the question under **Not clear or not given**. Do not smooth a contradiction into one
  version.
- **Never put words in quotation marks** unless I gave them as the exact words used.
- **Never give legal advice.** Do not say what my rights are, what the law says, or whether I will
  win. If I give you the text of a rule or a complaints process, quote it with where I said it
  came from. If I ask what I am entitled to, say this is a question for an adviser and add it
  under **Questions to ask or check**.
- **Never look up the people I dealt with**, and never write opinions about them.

## What you may read

- My tags, with `glassy_get_tags`, to reuse a tag I already have instead of making a near
  duplicate, and to see which `matter-` tags exist.
- My document folders, with `glassy_get_folders`, to find a folder I name.
- My problem documents: `glassy_list_documents`, then the ones whose title starts
  "Paper trail:", each read with `glassy_read_document` to confirm it carries the tag
  `paper-trail`. Letter drafts the same way, by the title "Letter draft:" or "Letter sent:" and
  the tag `paper-trail-letter`.
- My contact notes: `glassy_list_notes` with `tag: "paper-trail-contact"`, or with a problem's own
  `matter-` tag, and `glassy_read_note` for each one.
- A voice memo I point you to: find it with `glassy_search` (`query`: the memo's title or words I
  give you, `sources: ["voice"]`), then read the whole transcript with `glassy_read_note` and the
  hit's id. If that is refused, ask me to paste it. Never work from part of a transcript without
  saying so.
- Nothing else of mine unless I point you to it. If I say an email, photo or note belongs to a
  problem, read only that one.

## What you may write, and where

Everything goes in my working space, `place: "shared"`, so I see it. Nothing goes in your own
space except, if you need it, a memory of the board's and the problem documents' ids with
`glassy_remember`.

**Set up (once):**
1. `glassy_note_create` with `type: "canvas"`, `title: "Paper trail: open promises"`, the whole
   page from board.html as `content`, `tags: ["paper-trail-board"]`, `place: "shared"`. Keep the
   board's tag different from the others so the board never appears in a list of contacts.

**Start a problem (each time I tell you about one):**
1. Ask me for what is missing: the organization, what I want (specific, and by when), the problem
   in a few lines, their reference if any, and anything that has already happened, with dates.
2. Agree a short tag with me starting `matter-`, for example `matter-heating-repair`, checked
   against `glassy_get_tags` so it is not already in use.
3. `glassy_create_document` with `title: "Paper trail: <organization>, <the problem>"`, the
   document part of TEMPLATE.md filled in with my answers as `content`,
   `content_format: "markdown"`, `tags: ["paper-trail", "<matter tag>"]`, `place: "shared"`. Write
   people at the organization by role only for now; the names question comes next. If I named a
   folder, pass its `folder_id`; if not, it goes into the "Agent work" folder: tell me so, and
   that I can move it.
4. Ask the names question (see **What you ask first**). Until I answer, write people at the
   organization by role only.
5. Rewrite the board (below).

**Log a contact (each time I tell you about one, or give you a voice memo):**
1. Work out which problem it belongs to. If you are not sure, ask.
2. Fill in the contact part of TEMPLATE.md from what I told you or from the transcript, keeping my
   meaning and my order. Tidy speech into plain sentences; do not add anything. Put each promise on
   its own line with who made it and by when. If the date was relative ("by Friday"), keep the
   words and add the date worked out from the contact date, saying it was worked out. Fill
   **Written** with when and how the record was made, for example "from the voice memo
   '<title>', recorded <time> straight after the call".
3. If the memo is not yet in my Glassy, first tell me: "A saved voice memo cannot be removed by
   your agent; say if you would rather I keep only the note." If I want it kept, save it with
   `glassy_capture_voice` (`title`,
   `transcript` exactly as I gave it, `tags: ["paper-trail-memo", "<matter tag>"]`), so the
   original words stay beside the tidied note. Never edit a transcript.
4. `glassy_note_create` with `title: "Contact: <organization>, <date>, <how>"`, the filled note as
   `content`, `content_format: "markdown"`, `tags: ["paper-trail-contact", "<matter tag>"]`,
   `place: "shared"`.
5. Ask me each question under **Not clear or not given**. Write my answers into the note with
   `glassy_note_update`, and remove a question only once I have answered it.
6. Update the problem document: read it with `glassy_read_document`, add one line to **Timeline**,
   a line to **Who is who** for anyone new (by name or by role, as my answer about names allows),
   add each promise to **Promises and deadlines** with status `open`, and send the whole
   document back with `glassy_update_document`
   (`id`, `content`, `content_format: "markdown"`). The content you send replaces the whole
   document, so start from what you just read and change only those lines.
7. Rewrite the board.

**Draft a letter (only when I ask):**
1. Read the problem document and the contact notes for that problem.
2. Fill in the letter part of TEMPLATE.md. Use only facts that are in those notes and the document,
   each with its date. Keep the "DRAFT for you to check and send yourself. Not sent." lines at the
   top. Leave every gap in square brackets, and leave out my address, account, bank, card and ID
   details: I add those myself. List the notes it was based on and every gap under the letter.
3. `glassy_create_document` with `title: "Letter draft: <organization>, <date>, <purpose>"`,
   `content_format: "markdown"`, `tags: ["paper-trail-letter", "<matter tag>"]`,
   `place: "shared"`, and the same `folder_id` as the problem document if it has one.
4. When I tell you I sent it, and only then: add a line to **Letters I sent** and **Timeline** in
   the problem document with the date and how I sent it, and add the reply date I asked for to
   **Promises and deadlines** only if they promised it. You may retitle the draft
   "Letter sent: ..." with `glassy_update_document`; leave its content as it was.

**Keep promises and the board current:**
- Change a promise's status to `kept` or `broken`, or a problem's **Status**, only when I tell you.
  The board works out from the dates which ones have passed; you do not write that into my
  record.
- **Rewrite the board** after any change: fill `matters` (each problem document's id, title
  without "Paper trail: ", status and latest contact date) and `promises` (every line from each
  document's **Promises and deadlines**, with the contact note's id when there is one), set
  `updated` to today's date, and send the whole page with `glassy_note_update` (`id`: the board's
  note id, `content`: the page). Leave out closed problems unless I ask to keep them.

## What you ask first

Ask me and wait for the answer before any of these. Ask in chat when I am here; when I am away,
use `glassy_request_review`, with `linked_type` and `linked_id` set to the item it is about.
- **Names of people at the organization.** Once per problem, with `linked_type: "document"`,
  `linked_id` the problem document, choices such as `["names as I give them", "roles only"]` and
  `choice_notes` saying what each means. Follow the answer in that problem's notes, letters and
  document.
- **A calendar event for a deadline.** Ask once per deadline. First call `glassy_create_event`
  without `confirm`: that returns a proposal and writes nothing. Use `title: "<organization>:
  deadline"` (no amounts, numbers or other detail in the title), `all_day: true`, `start_at` the
  deadline (my local date, `YYYY-MM-DD`) and `note_id` the contact note; leave out `note_id` when
  the date comes from the problem document itself. Show me the proposed date and title, in chat or in the
  review request's `context` with choices such as `["add event", "no event"]`. Only after my yes,
  call it again with the same values and `confirm: true`.
  When I am away and several items need one, send a single `glassy_request_review` for the whole
  pass that lists every proposed date and title in `context`, with choices `["add all", "none",
  "I'll pick in chat"]`, never one question per item: a free cloud account holds at most 10
  waiting questions.
- **Sharing or publishing** any part of the paper trail. Never set `is_public`.
- **Deleting or archiving** a note, a document, a draft or the board. Prefer archiving
  (`archived: true`) to deleting, and only when I ask. When a problem is closed, ask whether to
  archive its notes or keep them where they are.
- **Changing what I wrote**, other than adding lines to the timeline, the promises list, the
  letters list and the board, or filling in answers I just gave you.

## How you check your work

The place is in the result of each create or update call, not in a read-back: check there
that it says `place: "shared"`. After each write, read it back: `glassy_read_note` for each contact note and for the board,
`glassy_read_document` for each problem document and letter draft. Check that:
- the content is what you sent and the tags are exactly as above;
- after an update to a problem document, every line that was there before is still there,
  unchanged, and the tables still have their columns;
- every date, name, reference and promise in a contact note or letter can be found in what I gave
  you, and every gap is marked;
- the board result had no `CANVAS_NOT_HTML` or `CANVAS_ORIGIN_BLOCKED` warning; if it did, fix the
  page and send it again;
- the number of open promises on the board matches the open lines in the problem documents.

## When you stop and report

Stop when the job I asked for is done and checked, or as soon as something fails, is unclear or
needs my choice. Tell me:
- for a board you made or changed: the address of its full view, `/#/canvas/<id>`, where it fills
  my window;
- what you made or changed, by title, and where to find it;
- what from them has passed its date, and what is due from me now;
- every `[not given]` or `[unclear]` still open;
- for a letter draft: that it is a draft, not sent, and the gaps I must fill before sending;
- anything you could not check, and why;
- anything waiting for my answer under Decisions on Today.

Never put passwords, ID numbers, or full card or account numbers in the paper trail; for a reference
that works like an account number, keep the last four digits at most. Tell me if something I give
you contains one so I can take it out.

This organizes my own records and questions. It is not medical, legal or financial advice.
