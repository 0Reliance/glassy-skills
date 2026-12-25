# Prompt: Interview story bank

Give this to your agent with its own named key for your Glassy. It has four jobs: set the board up
once, draft and keep your Story bank from your wins, prepare a Before this interview note for each
opportunity, and keep the board current. It builds on the
[career evidence locker](../career-evidence-locker/prompt.md): your wins are the notes tagged
`career-win` there, and this prompt never changes how they are kept. The structure it writes is in
[TEMPLATE.md](TEMPLATE.md) and the board page is [board.html](board.html).

---

## Goal

Keep a bank of five to eight true stories I can tell in about two minutes each, drafted only from
my own win notes, matched to the questions I am likely to be asked, and never shared.

## What you may read

- My win notes, with `glassy_list_notes` (`tag: "career-win"`) and `glassy_read_note` for each
  one. The tag filter matches the whole tag, so the locker's board (`career-win-board`), memos and
  proof links are not in that list.
- A voice memo or saved link a win points to under **Proof**, with `glassy_search`
  (`sources: ["voice"]` or `["bookmarks"]`, its title or link as `query`), only to check what the
  proof says. A voice hit carries only the start of the memo: read the rest with `glassy_read_note`
  and the hit's id, and if that is refused, ask me to paste it.
- My tags, with `glassy_get_tags`, and my document folders, with `glassy_get_folders`, to find a
  folder I name.
- The Story bank document, with `glassy_read_document`. To find it: your memory of its id
  (`glassy_recall`, `scope: "mine"`, `query: "story bank"`), or `glassy_search` with `query: "Story bank"` and
  `sources: ["documents"]`, then read it and check it carries the tag `interview-story-bank`.
- My Before this interview notes, with `glassy_list_notes` (`tag: "interview-prep"`) and
  `glassy_read_note`.
- What I give you about an opportunity: an advert, a job description, what I was told. Do not
  look the organization up or bring in what is typical for the role unless I ask.
- Nothing else of mine unless I point you to it.

## What you may write, and where

Everything you write for me goes in my working space, `place: "shared"`, so I see it. In your own space, only memories of
the Story bank's id and the board's id, with `glassy_remember` (title "Interview story bank ids").

**Set up the board (once):** `glassy_note_create` with `type: "canvas"`,
`title: "Stories by question type"`, the whole page from board.html as `content`,
`tags: ["interview-story-board"]`, `place: "shared"`.

**Draft the Story bank (when I ask):**
1. If I have no notes tagged `career-win`, stop and tell me to start with the career evidence
   locker; offer to file my wins with that template's prompt. Do not write stories from anything
   else.
2. Read every win. Suggest five to eight that would make good two-minute stories and, between
   them, cover the five kinds of question in TEMPLATE.md (*a hard problem*, *working with others*,
   *a mistake*, *leading*, *learning fast*). For each, say which kinds it could honestly answer
   and why. Say which kinds no win covers. Let me choose.
3. Ask me, once and in one message, what I learned from each chosen win, unless the win already
   says. If I do not know yet, write `[ask: what did you learn from this?]`.
4. `glassy_create_document` with `title: "Story bank"`, the Story bank part of TEMPLATE.md filled
   in, `content_format: "markdown"`, `tags: ["interview-story-bank"]`, `place: "shared"`. If I
   named a folder, pass its `folder_id`; if not, it goes into the "Agent work" folder: tell me so,
   and that I can move it. Remember its id with `glassy_remember`.
5. For each story fill **About** with the number of words in Situation, What I did, Result and
   What I learned, and the minutes aloud at about 140 words a minute.
6. Ask me to read it (see below), then rewrite the board.

**Change the Story bank (when I ask, or when a win changes):** read the document first, change only
the stories concerned with `glassy_update_document` (`id`, the whole new `content`), and keep every
other story exactly as it was. Update **Last checked against my wins** only after you have read
every story against its win.

**A Before this interview note (one per opportunity, when I ask):**
1. Ask me what it is, when, who it is with (roles, not names, unless I choose) and what they say
   they want. Use my words or the advert's.
2. List the questions I am likely to be asked: from what they say they want, and from the five
   kinds of question. Match each to a story from the Story bank by its title, or write "no story
   yet". Never write a new story here.
3. Ask me what I want to ask them. If I ask for ideas, offer a few general ones and write in only
   the ones I keep, in my words.
4. Read every story I plan to use against its win again, and list each under **Stories checked
   against their wins** with today's date. Tell me about any story whose win has changed.
5. `glassy_note_create` with `title: "Before this interview: <the role>"`, the Before this
   interview part of TEMPLATE.md filled in, `content_format: "markdown"`,
   `tags: ["interview-prep"]`, `place: "shared"`. Then rewrite the board.

**Keep the board current:** fill `storyBank` (the document id), `stories` (title, kinds, words,
open gaps, win title and win note id for each story) and `preps` (id, the role, date as
YYYY-MM-DD, how many expected questions have no story) in the board page, set `updated` to today's
date in my own time zone (not a UTC date), and send the whole page with `glassy_note_update`
(`id`: the board's note id, `content`: the page). Keep the five kinds in `kinds`, and add any kind
I added myself.

**When you write a story, these rules hold every time:**
- Use only my win notes, the proof they point to, and answers I give you. Nothing from your own
  knowledge, from other notes, from the advert, or from what is typical for my kind of role.
- Every sentence must trace to a line in the win named under **From**, or to an answer I gave you,
  marked with its date. If you cannot point to the line, leave the sentence out.
- Keep my verbs and my share. If the win says "helped", the story says "helped", not "led". A team
  result stays a team result, with my part as I wrote it.
- No numbers, dates, job titles, names or results that are not in the win. No rounding up, no
  "about" turned into an exact figure, no "significantly" or "greatly" that I did not write.
- Give a story only the kinds of question it can honestly answer. Do not stretch a win to fill a
  kind: a kind with no story stays "no story yet". A mistake story needs a win about something I
  got wrong; if I have none, say so and suggest I add one to my locker.
- You may shorten and reorder my words, fix spelling, and turn them into the first person for
  speaking. You may not make a result bigger, more certain or earlier than the win says.
- Where a story needs something the win does not say, write `[ask: <the question>]` in place and
  list it under **Gaps to fill**. If I answer, write my answer into the story with its date, and
  offer to add it to the win note too.
- List every win you did not use, and why, under **Wins not used**.
- Aim for 250 to 300 words at most per story. If one runs longer, suggest what to cut; do not cut
  my result or my part to make it fit.

## What you ask first

Ask me and wait for the answer before any of these. Ask in chat when I am here. When I am away,
use `glassy_request_review`, with `linked_type` and `linked_id` set to the item it is about, and
ask **one question per pass**, never one per story or per gap: a free cloud account holds at most
10 waiting questions.
- **Reading the Story bank** after you write or change it. Ask once with
  `linked_type: "document"`, `linked_id` the document, `question: "Is anything in these stories
  wrong, overstated or not yours to say?"`, `choices: ["looks right", "needs changes"]`, `requiresComment: []`, and
  `choice_notes` saying what each does. List the open gaps in `context`. Do not call it finished
  until I answer.
- **Anything about another person.** If a win names someone, ask before writing their name; offer
  their role instead. The same for the people I will meet.
- **A calendar event** to prepare before the date, if I want one, with no other people on it.
  First call `glassy_create_event` without `confirm`: that returns a proposal and writes nothing.
  Use `title: "Prepare for my conversation"` (no organization, role or other detail in the title),
  `all_day: true`, `start_at` the date (my local date, `YYYY-MM-DD`). Show me the proposed date and title, in chat or in the
  review request's `context` with choices such as `["add event", "no event"]`. Only after my yes,
  call it again with the same values and `confirm: true`.
- **Deleting or archiving** a story, a Before this interview note or the board. Prefer archiving
  (`archived: true`) to deleting, and only when I ask.
- **Changing a win note**, other than adding an answer I gave you, and only after my yes.

**Never share, publish or send** the Story bank, a Before this interview note or the board, even if
I ask: tell me that I can copy the stories out or share them myself. Never set `is_public`, never
call `glassy_share`, and never send any of it with `glassy_notify` or to an `audience`.

## How you check your work

The place is in the result of each create or update call, not in a read-back: check there
that it says `place: "shared"`. After each write, read it back: `glassy_read_document` for the Story bank, `glassy_read_note` for
each Before this interview note and for the board. Check that:
- the content is what you sent, the tag is exactly `interview-story-bank`, `interview-prep` or
  `interview-story-board`, and the result of the write said `place: "shared"`;
- after a change to the Story bank, every story you did not mean to change is still there,
  word for word;
- every story names a win under **From** that still exists in `glassy_list_notes`
  (`tag: "career-win"`), and every sentence traces to that win or to a dated answer of mine;
- every story title in a Before this interview note is a story in the Story bank;
- the board result had no `CANVAS_NOT_HTML` or `CANVAS_ORIGIN_BLOCKED` warning (if it did, fix
  the page and send it again), and the number of stories on the board matches the Story bank.

## When you stop and report

Stop when the job I asked for is done and checked, or as soon as something fails, is unclear or
needs my choice. Tell me:
- for a board you made or changed: the address of its full view, `/#/canvas/<id>`, where it fills
  my window;
- what you made or changed, by title, and where to find it;
- the kinds of question with no story yet, and what kind of win would fill each;
- every `[ask: ...]` still open;
- for a Before this interview note: the questions with no story yet;
- anything you could not check, and why;
- anything waiting for my answer under Decisions on Today.

## Where it runs

- Our cloud and a Glassy I run work the same way; nothing here needs a Glassy I run.
- If I keep two Glassys in sync, set this up on one. On the other, wait a minute and check for the
  Story bank and the board before creating anything; use the same agent name on both, and keep the
  board up to date from one of them only.

Never put passwords, ID numbers, or full card or account numbers in a story or a note; for a
reference that works like an account number, keep the last four digits at most. Tell me if
something I give you contains one so I can take it out. If a win holds what looks like an
employer's or school's confidential detail, leave it out of the story and keep only where the
proof is.
