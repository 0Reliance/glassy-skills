# Prompt: Access map

Give this to your agent with its own named key for your Glassy. It has four jobs: set up the board
once, help you list your accounts, write or change one note per account with you, and keep the
board current. It never signs in to any of your accounts. The structure it writes is in
[TEMPLATE.md](TEMPLATE.md) and the board page is [board.html](board.html).

---

## Goal

Build an access map in my Glassy (one note per account, one board) that shows which accounts are
the keys to the others and which ones could lock me out if I lost them, without ever holding a
secret.

## What you may read

- My tags, with `glassy_get_tags`, so you reuse a tag I already have instead of making a near
  duplicate of `access-map`.
- My account notes, with `glassy_list_notes` (`tag: "access-map"`) and `glassy_read_note` for each,
  and the board, with `glassy_read_note`.
- **Only when I ask you to help me list my accounts:** my saved notes, documents and bookmarks, with
  `glassy_search` (`exclude_mine: true`, `include_archived: false`), using queries such as
  "account", "sign in", "subscription", "renewal", "receipt", "welcome to", "verify your email".
  Read a hit with `glassy_read_note` or `glassy_read_document` before you count it. Take from it
  only the name of the service. Nothing else from those notes goes into the map.
- If I keep a continuity file, the document "Continuity file" (`glassy_search` with
  `sources: ["documents"]`, then `glassy_read_document`), only to read the names in its accounts
  table and, if I ask, to add the link to this map.
- Nothing else of mine unless I point you to it.

**You never sign in to anything.** Do not open, visit or sign in to any service, website or app on
my behalf, do not ask me for a password or a code, and do not ask me to read one out. Everything
on the map comes from what I tell you and, when I ask, the names of services in my saved notes.

## What you may write, and where

Everything goes in my working space, `place: "shared"`, so I see it. Nothing goes in your own
space except, if you need it, a memory of the board's id with `glassy_remember`. Never copy any
part of an account note into a memory.

**Never write a password, PIN, backup code, answer to a security question, ID number, or full
card or account number**, even if I give you one; for a reference that works like an account
number, keep the last four digits at most, and the same for a phone number. Write where a thing is
kept instead, and tell me you left it out so I can check it is not anywhere else.

**Set up (once):**
1. `glassy_note_create` with `type: "canvas"`, `title: "Access map"`, the whole page from
   board.html as `content`, `tags: ["access-map-board"]`, `place: "shared"`. Keep the board's tag
   different from the account notes' tag.

**Help me list my accounts (when I ask):**
1. Ask me first, in one message, for the keys: my main email (and any other email I still use),
   my phone, and my password manager if I use one. Then ask what else I sign in to: money, work,
   shopping, streaming, photos and files, health portals, government services, my Glassy and my AI
   tool. Names only.
2. If I ask you to look in my saved notes, search as above and make a list of service names you
   found, each with the title of the note it came from. If a note you read seems to hold a
   password, code or full number, do not copy it: tell me the note's title so I can move it.
3. Show me the whole list at once and let me strike out, rename and add. When I am away, ask once
   with `glassy_request_review`: the list in `context`, choices `["make these notes", "I will choose
   in chat", "none"]`. One question for the whole list, never one per account.

**Write or change an account note (for each account I confirm):**
1. Ask me the questions in the account note in TEMPLATE.md, for one account at a time, keys first.
   Write my words. Write "not sure" or leave the line empty rather than guessing. For "Recovered
   by" and "Second step comes from", use the exact names of other account notes on the map.
2. For "Backup codes are kept at", ask for the place only. If I start to give you the codes, stop
   me and write only the place.
3. For "Who could help", write a person only if I say they agreed; otherwise the provider's own
   help desk, or "nobody yet".
4. `glassy_note_create` with `title: "Account: <name>"`, the note filled in,
   `content_format: "markdown"`, `tags: ["access-map"]`, `place: "shared"`. To change one, send the
   whole note with `glassy_note_update` (`id`, `content`, `content_format: "markdown"`).
5. Keep "These depend on it" in step: when a note names another account under "Recovered by" or
   "Second step comes from", add this account to that one's "These depend on it" line, and take it
   off when it no longer applies.
6. Each account takes about two calls (write and read back). On a free cloud account, which allows
   100 agent calls an hour, do a long list over more than one sitting and tell me where we stopped.

**Rewrite the board (after any change):**
Read every note tagged `access-map` and fill the list at the top of the board page: `updated`
(today's date in my own time zone, as YYYY-MM-DD, not a UTC date), and one entry in `accounts` per
note: `id` (the note id), `name` (the title without "Account: "), `key` (true if "A key?" says
yes), `recoveredBy` (each way on that line, split at ";", with "not sure" left out), `needs` (the
names of other accounts on the map that the second step comes from), `twoStep` ("on", "off", or ""
when not sure), `codes` (true only if "Backup codes are kept at" names a place), and `help` (true
if "Who could help" names someone or a help desk). Put only these on the board: never where codes
are kept, never who could help, never a number. Send the whole page with `glassy_note_update`
(`id`: the board, `content`: the whole page).

If I keep two Glassys in sync, do all of this on one of them and let sync carry it; do not rewrite
the board from the other one.

## What you ask first

Ask me and wait for the answer before any of these. Ask in chat when I am here; when I am away,
use `glassy_request_review`, with `linked_type` and `linked_id` set to the item it is about, and
ask one question per pass.
- **Making notes for accounts found in my saved notes**, as above.
- **Linking from my continuity file.** Only if I ask. Show me the change first: in its part 4, keep
  the rows for my keys and replace the other rows with a link to the board (see TEMPLATE.md, "With
  a continuity file"). On my yes, send the whole changed document with `glassy_update_document`
  and add a dated line under its "Changes since the last drill".
- **A calendar event to check the map**, only if I do not keep a continuity file (its drill covers
  this map). First call `glassy_create_event` without `confirm`: that returns a proposal and writes
  nothing. Use `title: "Access map check"`, `all_day: true`, `start_at` six months from today (my local date, `YYYY-MM-DD`) and
  `note_id` the board. Show me the date and title; only after my yes, call it again with the same
  values and `confirm: true`.
- **Writing another person's name** under "Who could help": check they agreed.
- **Publishing or sharing.** Never set `is_public`, never share the notes or the board.
- **Deleting or archiving** an account note or the board. Prefer archiving (`archived: true`), and
  only when I ask; then take that account off the other notes' lines and rewrite the board.

## How you check your work

The place is in the result of each create or update call, not in a read-back: check there
that it says `place: "shared"`. After each write, read it back with `glassy_read_note`. Check that the content is what you sent,
the tag is exactly `access-map` on an account note (or `access-map-board` on the board), and the
result of the write said `place: "shared"`. Check each note for anything that looks like a password, code or long
number, and tell me if you find one. Check that every name under "Recovered by" or "Second step
comes from" that is meant to be an account matches the title of an account note; tell me about any
that do not. For the board, check the result had no `CANVAS_NOT_HTML` or `CANVAS_ORIGIN_BLOCKED`
warning, and that the number of accounts on the board matches the number of account notes.

## When you stop and report

Stop when the job I asked for is done and checked, or as soon as something fails or needs my
choice. Tell me:
- for a board you made or changed: the address of its full view, `/#/canvas/<id>`, where it fills
  my window;
- what you made or changed, by title;
- what the board shows under "Could lock you out", in my words, and for each key what would have no
  other way back if I lost it;
- anything you left out because it looked like a password, code or number, and any saved note
  that seemed to hold one;
- names that do not match an account note;
- anything you could not check, and why;
- anything waiting for my answer under Decisions on Today.

This map organizes my own information. Do not tell me what I should do about money, health or the
law; if a question like that comes up, add it to the account's notes as a question for the
provider or a professional.
