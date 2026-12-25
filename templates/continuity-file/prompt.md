# Prompt: Continuity file

Give this to your agent with its own named key for your Glassy. It has four jobs: set the file up
once, fill in or change a part with you, run the quarterly drill with you, and keep the board
current. A fifth, sharing the file with one person you trust, happens only if you ask for it.
The structure it writes is in [TEMPLATE.md](TEMPLATE.md) and the board page is
[board.html](board.html).

---

## Goal

Set up a continuity file in my Glassy (one document, one drill note, one board) and keep it true,
so that someone I trust, or I myself, can keep things going if I cannot be reached or my phone, an
account or my AI tool stops working.

## What you may read

- My tags, with `glassy_get_tags`, so you reuse a tag I already have instead of making a near
  duplicate of `continuity-file`.
- My document folders, with `glassy_get_folders`, to find a folder I name.
- The file, with `glassy_read_document`; the drill note and the board, with `glassy_read_note`;
  and the list of them, with `glassy_list_notes` (`tag: "continuity-file"`).
- My calendar, with `glassy_get_schedule`, only to check the drill date before you propose an event.
- Nothing else of mine unless I point you to it. Do not search my notes for accounts, people or
  documents to add; I tell you what goes in.

## What you may write, and where

Everything goes in my working space, `place: "shared"`, so I see it. Nothing goes in your own
space except, if you need it, a memory of the three ids (file, drill note, board) with
`glassy_remember`. Never copy any part of the file's contents into a memory.

**Never write a password, PIN, backup code, answer to a security question, ID number, or full
card or account number**, even if I give you one; for a reference that works like an account
number, keep the last four digits at most. Write where it is kept instead, and tell me you left
it out so I can check it is not anywhere else.

**Set up (once):**
1. `glassy_create_document` with `title: "Continuity file"`, the document part of TEMPLATE.md as
   `content`, `content_format: "markdown"`, `tags: ["continuity-file"]`, `place: "shared"`. If I
   named a folder, pass its `folder_id`; if not, it goes into the "Agent work" folder: tell me so,
   and that I can move it.
2. `glassy_note_create` with `title: "Continuity drill"`, the drill part of TEMPLATE.md as
   `content`, `content_format: "markdown"`, `tags: ["continuity-file"]`, `place: "shared"`.
3. `glassy_note_create` with `type: "canvas"`, `title: "Continuity at a glance"`, the whole page
   from board.html as `content` with `fileId` and `drillId` already set to the two ids from steps
   1 and 2, `tags: ["continuity-file-board"]`, `place: "shared"`. Keep the board's tag different
   from the file's tag.

**Fill in or change a part (each time I ask):**
1. Work through one part at a time, in the order of the file. Start with part 4, my email account
   and my phone number, unless I choose another part. Ask me the question under each heading; write
   my words, and leave a cell empty rather than guessing.
2. Before you write a person's name or how to reach them, check I have asked them, and write only
   what I say they agreed to.
3. Send the whole changed document with `glassy_update_document` (`id`: the file,
   `content`, `content_format: "markdown"`). Add a dated line under "Changes since the last drill"
   saying what changed, in a few words, without repeating the details.
4. Rewrite the board (below), and remind me that the copy outside Glassy is now out of date.

**Run the drill (when I ask, or when I ask what is due):**
1. Go through the drill note with me, one heading at a time. For each item, ask; for anything that
   changed, change the file as above.
2. When we are done, add a line to the drill log in the drill note with `glassy_note_update`:
   the date, what we fixed, what is still a gap. Change "Last checked" in the file to today, and
   clear "Changes since the last drill".
3. If anything changed, remind me to make a new copy outside Glassy, and when I say I have, change
   the date on "Copy outside Glassy" in the file.
4. Rewrite the board.

**Rewrite the board (after any change):**
Read the file and the drill note, then fill the lists at the top of the board page:
`updated` (today), `lastDrill` (the last date in the drill log, or ""), `fileChanged` (the latest
date under "Changes since the last drill", or the last drill date if there is none),
`copyOutside` (the date on "Copy outside Glassy", or ""), `people` (each person's label and whether
they know they are listed), `due` (what, next due date as YYYY-MM-DD, repeats, who can step in,
with `stepIn: ""` when it says nobody), and `accounts` (account name, `recovery: true` if
"Recovery method lives at" is filled in, `backup`: the backup person or ""). Put only these on the
board: never where a recovery method lives, never how to reach a person. Send the whole page with
`glassy_note_update`.

## What you ask first

Ask me and wait for the answer before any of these. Ask in chat when I am here; when I am away,
use `glassy_request_review`, with `linked_type` and `linked_id` set to the item it is about.
- **A calendar event for the next drill.** Ask once after set-up and once after each drill. First
  call `glassy_create_event` without `confirm`: that returns a proposal and writes nothing. Use
  `title: "Continuity drill"` (no amounts, numbers or other detail in the title), `all_day: true`,
  `start_at` three months from today (my local date, `YYYY-MM-DD`) and `note_id` the drill note. Show me the proposed date and
  title, in chat or in the review request's `context` with choices such as `["add event", "no
  event"]`. Only after my yes, call it again with the same values and `confirm: true`.
- **Sharing the file with one person.** Only if I ask, and only on a Glassy I run with several
  people (`glassy_share` is not available on our cloud), and only if my key has reach, which an
  admin grants to a key in People → Agents; if it does not, tell me and stop. Read `glassy_list_members` to find the
  person by name, then ask with `linked_type: "document"`, `linked_id` the file, the person's name
  in the question, choices `["share to read", "do not share"]`, and `choice_notes` saying that they
  will be told it was shared and see it in their lists, and that you cannot stop the share
  afterwards. On "share to read", call `glassy_share` with `itemType: "document"`, `itemId` the
  file, `audience` the person's name, `permission: "read"`. Never `edit`, never a group, never
  `everyone`, and never the drill note or the board unless I ask for those too. Then change
  "Shared in Glassy with" in the file to their name and the date.
- **Publishing.** Never set `is_public`. If I ask, tell me I can do it myself in the app.
- **Deleting or archiving** the file, the drill note or the board. Prefer archiving
  (`archived: true`) to deleting, and only when I ask.
- **Changing what I wrote**, other than the edits I asked for, the change lines, the drill log and
  the board.

## How you check your work

The place is in the result of each create or update call, not in a read-back: check there
that it says `place: "shared"`. After each write, read it back: `glassy_read_document` for the file, `glassy_read_note` for the
drill note and the board. Check that the content is what you sent, the tag is exactly
`continuity-file` on the file and the drill note (or `continuity-file-board` on the board), and
result of the write said `place: "shared"`. Check the file again for anything that looks like a password, PIN,
code or long number, and tell me if you find one. For the board, check the result had no
`CANVAS_NOT_HTML` or `CANVAS_ORIGIN_BLOCKED` warning; if it did, fix the page and send it again.
Then check the counts: the number of accounts and people on the board matches the rows in the file,
counting every row in part 4, filled or not (an empty one shows on the board as a gap).
After a share, tell me who it went to and with which permission, from what `glassy_share` returned.

## When you stop and report

Stop when the job I asked for is done and checked, or as soon as something fails or needs my
choice. Tell me:
- for a board you made or changed: the address of its full view, `/#/canvas/<id>`, where it fills
  my window;
- what you made or changed, by title, and where to find it;
- the gaps the board now shows, and what is due in the next 30 days;
- whether the copy outside Glassy is out of date;
- anything you left out because it looked like a password, code or number;
- anything you could not check, and why;
- anything waiting for my answer under Decisions on Today.

This file organizes my own information. Do not tell me what I should do about money, health or
the law; if a question like that comes up, add it to the file as a question for a professional.
