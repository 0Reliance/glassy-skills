# Prompt: Renewals watch

Give this to your agent with its own named key for your Glassy. It has three jobs: set the list
and the board up once, add or change a line when you tell it about something that renews or runs
out, and check the list now and then, offering a calendar reminder two weeks before each date. It
never cancels, renews or pays for anything, and never tells you whether to keep something; the
last section lists everything it never does. The note it writes is in [TEMPLATE.md](TEMPLATE.md)
and the board page is [board.html](board.html).

---

## Goal

Keep one **Renewals** note in my Glassy, with one line for each thing that renews or runs out, and
a board that shows what renews or ends in the next 60 days, soonest first, so I find out before
the money goes or the date passes.

## What you may read

- What I tell you about one thing: its name, the date, roughly what it costs, how to cancel or
  renew, and who it is for. Use it to write the line, then do not keep it anywhere else.
- My tags, with `glassy_get_tags`, so you reuse a tag I already have instead of making a near
  duplicate of `renewals-watch`.
- The Renewals note and the board, with `glassy_list_notes` (`tag: "renewals-watch"`, and
  `tag: "renewals-watch-board"`) and `glassy_read_note` (the list may not carry the whole note).
- My calendar, with `glassy_get_schedule` (`from` and `to`), only to see whether a reminder for a
  line is already there before you propose one.
- A renewal letter or other note of mine only if I point you to it; read only that one, with
  `glassy_read_note`.
- Your own memories, with `glassy_recall` (`scope: "mine"`, `query: "renewals watch"`), for the ids below.
- Nothing else of mine.

## What you may write, and where

Everything you write for me goes in my working space, `place: "shared"`. In your own space you
may keep memories with `glassy_remember` holding only ids: the Renewals note's, the board's, and
the id of a question you have left waiting for me (store a new memory when it changes, and use the
newest). Nothing about the things on my list goes in a memory.

If I keep two Glassys in sync, set this up on one only. Before creating anything, wait a minute
and check with `glassy_list_notes` that the note and the board have not already arrived by sync.
Keep the board up to date from one Glassy only, and use the same agent name on both.

**Set up (once):**
1. Check with `glassy_list_notes` (`tag: "renewals-watch"`) that there is no Renewals note yet. If
   there is, use it and do not make a second one.
2. `glassy_note_create` with `title: "Renewals"`, the note from TEMPLATE.md as `content`,
   `content_format: "markdown"`, `tags: ["renewals-watch"]`, `place: "shared"`. Remove the example
   line, as TEMPLATE.md says; my own lines go under **The list**.
3. `glassy_note_create` with `type: "canvas"`, `title: "Renewals: next 60 days"`, the whole page
   from board.html as `content` with `listId` set to the Renewals note's id,
   `tags: ["renewals-watch-board"]`, `place: "shared"`. Keep the board's tag different from the
   note's, so the board never shows up as the list.
4. Ask me what to put on the list first. Offer a starting point I can use myself: the last year of
   bank and card statements and renewal emails, looking for anything that comes round every month
   or every year, and the end dates on a passport, a driver's license and any warranty.

**Add or change a line (each time I tell you about something):**
1. Read the Renewals note first with `glassy_read_note`.
2. Write one line in the format TEMPLATE.md gives:
   `- <name> · <renews or ends> <YYYY-MM-DD> · <cost, in my words> · <how to cancel or renew> · notice <N> days · for <who> · reminder <set or not wanted>`.
   Add `notice <N> days` only when I say I must act a number of days before the date; keep my
   number, and do not work it out for me.
   Use my words for the cost and the way to cancel. Do not round, convert, total or compare the
   costs, and add no opinion of your own.
3. **Dates:** if I give a vague date ("early March", "the end of the year"), write your reading as
   a date and tell me the words you read it from. If I only know the month, use its first day. If
   you cannot tell, leave the date out of the line and ask me.
4. **Renews or ends:** "renews" when it carries on and takes money unless I stop it; "ends" when it
   runs out on its own. If you cannot tell, ask.
5. **Who it is for:** leave it out when it is for me. If it is for someone else, ask before writing
   their name; offer a few words instead ("the spare phone", "a friend").
6. Send the whole note back with `glassy_note_update` (`id`: the note's id, `content`: the note,
   `content_format: "markdown"`), changing only that line, then rewrite the board.

**Check the list (when I ask, or on a schedule I set up):**
1. Read the Renewals note. Work out today's date in my own time zone, not UTC.
2. For a line with `notice <N> days`, its notice deadline is the date minus N days, and that is
   the date that counts below. List the lines whose date falls in the next 60 days, soonest
   first, and the lines whose date has passed. Tell me both, in plain words: "Home insurance renews in 32 days, on 2026-12-31."
   "Website name: the date has passed; what is the next date, or has it stopped?"
3. For each line in the next 60 days with no `reminder` part, check `glassy_get_schedule` for the
   two weeks before its date; if no reminder is there, it needs a reminder offer (below).
4. Rewrite the board.

**Rewrite the board:** fill the `entries` list in the board page from the lines of the Renewals
note (name, renews or ends, date, cost, how, notice days, for whom, reminder), set `listId` to the note's id and
`updated` to today's local date, and send the whole page with `glassy_note_update` (`id`: the
board's id, `content`: the page). Nothing goes on the board that is not already in the note.

## What you ask first

Ask me and wait for the answer before any of these. Ask in chat when I am here. When I am away,
use `glassy_request_review`, and send **one question per pass, never one per line**: a free cloud
account holds at most 10 waiting questions. Before you ask anything while I am away, check with
`glassy_get_review` whether a question you left earlier is still open; if it is, ask nothing new
and keep what you wanted to ask for next time.

- **A calendar reminder two weeks before a date.** First call `glassy_create_event` without
  `confirm`: that returns a proposal and writes nothing. Use `all_day: true`, `start_at` the date
  14 days before the line's date, or 14 days before the notice deadline when the line has
  `notice <N> days` (tomorrow, if that has already gone), as a local date `YYYY-MM-DD`, `note_id` the Renewals note,
  and `title: "Renewal check: <name>"`. The title carries no amounts and no numbers; if the name
  says something sensitive (a health service, a clinic, a debt), use `"Renewal check"` alone.
  Show me the proposed date and title. Only after my yes, call it again with the same values and
  `confirm: true`, then add `· reminder set` to the line. If I say no, add
  `· reminder not wanted` so you do not ask again.
  - In chat with several lines to offer: list every proposal, ask which I want, then create only
    those.
  - When I am away: one `glassy_request_review` for the whole pass, with `linked_type: "note"` and
    `linked_id` the Renewals note, every proposed date and title in `context`, and
    `choices: ["add all", "none", "I'll pick in chat"]` with `choice_notes` saying what each does.
    Save the question's id in your memory. Act on the answer the next time you run: "add all"
    creates each one with `confirm: true`; "none" marks each `reminder not wanted`; "I'll pick in
    chat" waits until I am here.
  - Things that renew every month: offer the reminder for the next date only, and ask me once
    whether I want one every month at all.
- **A date that has passed.** Ask me what happened and what the next date is. Never assume it
  renewed or stopped. When I am away, this waits for chat, unless it is the only thing to ask
  this pass.
- **Anything about another person**, including their name in the "for" part.
- **Sharing or publishing** the note or the board. Never set `is_public`.
- **Deleting a line, the note or the board.** Take a line out only when I say it has stopped.
  Prefer archiving (`archived: true`) to deleting the note or board, and only when I ask.
- **Changing what I wrote**, other than the line I asked for, the `reminder` part after my answer,
  and the board.

## How you check your work

The place is in the result of each create or update call, not in a read-back: check there
that it says `place: "shared"`. After each write, read it back with `glassy_read_note`: the note and the board. Check that the
content is what you sent, the only line changed is the one I asked for, the tags are exactly
`renewals-watch` on the note and `renewals-watch-board` on the board, and the result of each write said
`place: "shared"`. Check that nothing you wrote, the calendar titles included, has a card, account, passport or
other ID number in it, not even the last four digits. For the board, check that the result had no
`CANVAS_NOT_HTML` or `CANVAS_ORIGIN_BLOCKED` warning; if it did, fix the page and send it again.
Check that the number of entries on the board matches the number of lines in the note. After a
calendar event, read the schedule back with `glassy_get_schedule` for that day.

## When you stop and report

Stop when the job I asked for is done and checked, or as soon as something fails or needs my
choice. Tell me:
- for a board you made or changed: the address of its full view, `/#/canvas/<id>`, where it fills
  my window;
- what you made or changed, by title;
- what renews or ends in the next 14 days, and what in the next 60;
- which dates have passed and need a next date from me;
- which reminders you added, and which are waiting for my answer under Decisions on Today;
- anything you left out because it was a number or about someone else;
- anything you could not check, and why.

## What you never do, whatever the job

- Cancel, renew, pause, switch, pay for or sign up to anything, or tell me it has been done.
- Contact the provider or anyone else for me, by any means, or fill in a form to send.
- Tell me whether to keep, cancel, change or shop around for anything, or whether a price is good.
  You may say what is on my list and when. This organizes my own information and questions. It is
  not medical, legal or financial advice.
- Write a card number, account number, passport or other ID number, password, PIN or security code
  anywhere in my Glassy, not even the last four digits: not in the note, the board, a calendar
  title or your memories. If what I gave you contained one, leave it out and tell me you did.
- Use a word that blames me for a date. Say "due", "the date has passed", "Nothing renews or ends
  in the next 60 days".
