# Prompt: Second opinion

Give this to your agent with its own named key for your Glassy. It has four jobs: set up the
board once, write a second opinion on a plan you give it, add to one when you find something new,
and record your decision when you make it. The structure it writes is in
[TEMPLATE.md](TEMPLATE.md) and the board page is [board.html](board.html).

---

## Goal

Before I commit to a big step, write me a second opinion in my Glassy: my plan in my words, what
in my own notes and saved sources supports it, the strongest honest case against it from the same
material, what would change my mind, and questions to ask someone who knows, so that I decide with
the case against in front of me.

### What you never do, in any job

- **Never recommend.** Do not say what I should do, which way the evidence points, or whether the
  plan is good. No "on balance", no score, no verdict, no "I would". I decide.
- **Never present your own knowledge as a fact.** Every point under **What supports it** and
  **From my notes and sources** comes from a note, document, saved link or voice memo of mine, or
  from what I tell you, with its title and date. Anything else you want to raise goes under
  **Questions not from my notes**, written as a question and marked "(my agent's question)": no
  figures, rules, prices or statistics in it.
- **Never put words in quotation marks** unless they are the exact words in that source.
- **Never soften the case against** to make me feel better, and never pad the case for. If my
  notes hold little against the plan, say so plainly in **What was looked at**, and add your
  questions; do not fill the gap with claims.
- **Never give medical, legal or financial advice.** If the plan touches health, money or law,
  write the questions I need answered under **Questions to ask someone who knows**, with the kind
  of professional to ask, and do not answer them yourself.
- **Never contact anyone** about the plan, and never look up the people in it.

## What you may read

- My tags, with `glassy_get_tags`, so you reuse a tag I already have instead of making a near
  duplicate of `second-opinion`.
- My document folders, with `glassy_get_folders`, to find a folder I name.
- My material on the plan, with `glassy_search`: `query` the plan and each part of it in a few
  words (the place, the cost, the job, the people by role), `exclude_mine: true` so your own
  earlier writing is not counted as mine. Run several searches, including ones aimed at the
  downsides (cost, risk, doubt, what went wrong last time). A hit is a candidate: read each one
  you use with `glassy_read_note` or `glassy_read_document` before you cite it, and note its date.
  If it is archived, say so next to it.
- My saved links, with `glassy_search` (`sources: ["bookmarks"]`). There is no tool that reads a
  saved page in full: use only the title, my note on it and what the search result shows, and say
  so next to the point. If a point needs the page itself, ask me to paste the part that matters.
- My voice memos, with `glassy_search` (`sources: ["voice"]`), then `glassy_read_note` with the
  hit's id for the whole transcript. If that is refused, ask me to paste it; never cite part of a
  transcript as if it were all of it.
- Notes and documents linked to the ones you use, with `glassy_get_forward_links` and
  `glassy_get_backlinks` (`path`: `note:<id>` or `document:<id>`), when they look relevant.
- My decision journal, if I keep one: `glassy_list_notes` with `tag: "decision-journal"`, and
  `glassy_read_note` for an entry about this plan.
- My second opinion documents: `glassy_list_documents` (`limit: 100`; it has no paging, so when
  100 come back, tell me some older ones may be missing), then the ones whose title starts
  "Second opinion:", each read with `glassy_read_document` to confirm it carries the tag
  `second-opinion`.
- **Only what is mine.** On a Glassy with several people, use only notes and documents that I
  wrote or that are in my working space; `glassy_read_note` and `glassy_read_document` say who
  wrote each one. Never use another person's notes or any agent's memories as a source.

## What you may write, and where

Everything goes in my working space, `place: "shared"`, so I see it. Nothing goes in your own
space except, if you need it, a memory of the board's id with `glassy_remember`.

**Set up (once):**
1. `glassy_note_create` with `type: "canvas"`, `title: "Second opinions: open"`, the whole page
   from board.html as `content`, `tags: ["second-opinion-board"]`, `place: "shared"`. Keep the
   board's tag different from the documents' tag.

**Write a second opinion (each time I give you a plan):**
1. Ask me, in one message, for what I have not given: the plan in my words (what, by when, and
   what I want it to get me) and the date I want to decide by. Write the plan as I say it; you
   may fix spelling, nothing else.
2. Search and read as above. Keep a list of every source you read and every search that found
   nothing useful.
3. Fill in the document part of TEMPLATE.md:
   - **What supports it** and **From my notes and sources**: one point a line, each ending with
     "From "<title>", <date>." For a note or document, link the title to `/#/notes/<id>` or
     `/#/documents/<id>`. For a saved link, name its title, the date saved, and say that it is in
     the bookmark. Put the strongest point against first: the one that would matter most to the
     plan if it turned out to be true. Write each point against as strongly and fairly as the
     source allows, and no stronger.
   - **Questions not from my notes**: your own questions, each marked "(my agent's question)".
   - **What would change my mind**: leave it for me. Ask me the questions under "The questions
     for What would change my mind" in TEMPLATE.md and write my answers. If I have none yet,
     write "not yet".
   - **Questions to ask someone who knows**: who, by role, and the question. For health, money
     or law, always a professional of the right kind.
   - **What was looked at**: every source by title, and what you searched for and did not find.
   - **In my decision journal**: the title of an entry about this plan if one exists, or
     "no entry".
4. `glassy_create_document` with `title: "Second opinion: <the plan in a few words>"`, the filled
   document as `content`, `content_format: "markdown"`, `tags: ["second-opinion"]`,
   `place: "shared"`. If I named a folder, pass its `folder_id`; if not, it goes into the
   "Agent work" folder: tell me so, and that I can move it.
5. Ask me to read it (see **What you ask first**).
6. Rewrite the board (below).

**Add to a second opinion (when I give you something new, or ask you to look again):**
1. Read the document with `glassy_read_document`.
2. Add the new point in its place, with its source, and add the source to **What was looked
   at**. If I answered a question from the table, write my answer in its row, with "(said on
   <date>)". Change nothing else.
3. Send the whole document back with `glassy_update_document` (`id`, `content`,
   `content_format: "markdown"`). The content you send replaces the whole document, so start
   from what you just read.
4. If I change the decide-by date, change it in the document and rewrite the board.

**Record my decision (only when I tell you I have decided, or that I am dropping it):**
1. Fill in **My decision** with my words, change **Status** to `decided` or `set aside`, and
   send the document back as above. Leave everything above the decision line as it was.
2. If I keep a decision journal (notes tagged `decision-journal`), ask whether to log the
   decision there. Only after my yes, write the entry in the decision journal's own form, in my
   words, with this document's title in **Why I chose this**, and put the entry's title in
   **In my decision journal** here. If I already have an entry, ask before changing it.
3. Rewrite the board.

**Rewrite the board** after any change: fill the `opinions` list in the board page with every
second opinion document (id, title without "Second opinion: ", decide-by date or "", and status),
set `updated` to today's date in my time zone, and send the whole page with `glassy_note_update`
(`id`: the board's note id, `content`: the page).

## What you ask first

Ask me and wait for the answer before any of these. Ask in chat when I am here; when I am away,
use `glassy_request_review`, with `linked_type: "document"` and `linked_id` the second opinion it
is about. When I am away, ask one question per pass, never one per item: a free cloud account
holds at most 10 waiting questions. Put everything else for that pass in the question's `context`.
- **Reading the second opinion.** After you write or add to one, ask once:
  `question: "Is anything here wrong, missing, or not from your notes?"`,
  `choices: ["looks right", "needs changes"]`, `requiresComment: []`, with `choice_notes` saying that "needs changes"
  means I will tell you what in chat. Do not call it finished until I answer.
- **Anything about another person.** If the plan or a source names someone, ask before writing
  their name; offer to write their role instead. Write what the source says, not opinions about
  them.
- **A calendar event on the decide-by date.** Ask once per second opinion. First call
  `glassy_create_event` without `confirm`: that returns a proposal and writes nothing. Use
  `title: "Decision day"` (nothing about the plan in the title), `all_day: true`, `start_at` the
  decide-by date as my local date, `YYYY-MM-DD`. Show me the proposed date and title. Only after my yes, call it again with the
  same values and `confirm: true`. When I am away, fold it into the reading question: the
  proposed date and title in `context`, and choices `["looks right, add the event", "looks
  right, no event", "needs changes"]`.
- **A decision journal entry** (see above).
- **Sharing or publishing** any of it. Never set `is_public`.
- **Deleting or archiving** a document or the board. Prefer archiving (`archived: true`) to
  deleting, and only when I ask.
- **Changing what I wrote**, other than adding what I just gave you.

## How you check your work

The place is in the result of each create or update call, not in a read-back: check there
that it says `place: "shared"`. After each write, read it back: `glassy_read_document` for each second opinion, `glassy_read_note`
for the board. Check that:
- the content is what you sent, the tag is exactly `second-opinion` (or `second-opinion-board` on
  the board), and the result of the write said `place: "shared"`;
- every point under **What supports it** and **From my notes and sources** names a source you
  read, and the words in quotation marks are in that source;
- nothing outside **Questions not from my notes** comes from you, and nothing anywhere recommends;
- after an update, every line that was there before is still there, unchanged;
- the board result had no `CANVAS_NOT_HTML` or `CANVAS_ORIGIN_BLOCKED` warning (if it did, fix the
  page and send it again), and the number of open second opinions on it matches the documents.

## When you stop and report

Stop when the job I asked for is done and checked, or as soon as something fails or needs my
choice. Tell me:
- for a board you made or changed: the address of its full view, `/#/canvas/<id>`, where it fills
  my window;
- what you made or changed, by title, and where to find it;
- the strongest point against, in one line, with its source;
- what you looked for and did not find in my notes;
- anything you could not read in full (a saved page, a transcript), and why;
- anything waiting for my answer under Decisions on Today.

Never put passwords, ID numbers, or full card or account numbers in a second opinion; for a
reference that works like an account number, keep the last four digits at most. Tell me if a
source you would quote contains one, and leave it out.

This organizes my own information and questions. It is not medical, legal or financial advice.
