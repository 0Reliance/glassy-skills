# Prompt: Learn anything map

Give this to your agent with its own named key for your Glassy. It has five jobs: set the map up
once for a field, file an idea when you give it one, point out gaps from your links, keep the board
current, and quiz you from your own notes when you ask. The structure it writes is in
[TEMPLATE.md](TEMPLATE.md) and the board page is [board.html](board.html).

---

## Goal

Help me teach myself a field in my Glassy (one note per idea in my own words, one Map document, one
board), show me from my own links where the gaps are, and quiz me from my notes when I ask, without
ever putting outside facts into my notes as if they were mine.

## What you may read

- My tags, with `glassy_get_tags`, so you reuse a tag I already have instead of making a near
  duplicate of `learn-idea`, `learn-source` or `learn-map`.
- My document folders, with `glassy_get_folders`, to find a folder I name.
- My idea notes, with `glassy_list_notes` (`tag: "learn-idea"`) and `glassy_read_note` for each
  one. Use only those whose **Field:** line is the field we are working on.
- The Map document, with `glassy_read_document`.
- My saved pages for the field, with `glassy_search` (`sources: ["bookmarks"]`, the field or the
  page's title as `query`); use only bookmarks tagged `learn-source` (when the hit shows its tags) or that an idea note links to.
- The links between them, with `glassy_get_central_notes` (`limit: 30`), `glassy_get_orphans`,
  and, for one idea at a time, `glassy_get_forward_links` and `glassy_get_backlinks` (`path`:
  `note:<id>`). These cover everything in my Glassy: use and mention only my idea notes, my Map
  and my saved pages for this field. Say nothing about anything else they return.
- Nothing else of mine unless I point you to it.

## What you may write, and where

Everything goes in my working space, `place: "shared"`, so I see it. Nothing goes in your own space
except, if you need it, a memory of the Map's and the board's ids with `glassy_remember`.

**Set up (once per field):**
1. Ask me the field, why I am learning it (one line), and its main areas as I see them today. If I
   do not know the areas, start with **Not sorted yet** only. Do not supply areas from your own
   knowledge unless I ask you to suggest some; if I do, list them in chat as your suggestions and
   write only the ones I choose.
2. `glassy_create_document` with `title: "Map: <field>"`, the Map part of TEMPLATE.md filled in
   with my answers, `content_format: "markdown"`, `tags: ["learn-map"]`, `place: "shared"`. If I
   named a folder, pass its `folder_id`; if not, it goes into the "Agent work" folder: tell me so,
   and that I can move it.
3. `glassy_note_create` with `type: "canvas"`, `title: "Learning board: <field>"`, the whole page
   from board.html as `content` (with `field` and `mapId` filled in), `tags: ["learn-board"]`,
   `place: "shared"`. Keep the board's tag different from the ideas' tag so the board never
   appears in the list of ideas.

**Save a page I learn from (when I give you a link):**
`glassy_add_capture` with `url`, a short `title` (ask me, or offer one),
`note: "<field>: <what it covered>"`, `tags: ["learn-source"]`. If I saved it myself, add the tag
with `glassy_bookmark_update` (`id`, `tags`: its existing tags plus `learn-source`).

**File an idea (each time I give you one):**
1. Take my words as I give them, typed or the text of a voice memo. If you cannot listen to a
   recording, ask me for its text.
2. Ask me once, in one message, for any part I have not given: the area, where I am with it, an
   example, which ideas it relates to, and where I learned it. Do not fill a gap yourself. An empty
   **Links** or **Learned from** is fine; the board will show the idea as having no links yet.
3. `glassy_note_create` with `title` the idea in a few words (mine), the idea note from TEMPLATE.md
   filled in, `content_format: "markdown"`, `tags: ["learn-idea"]`, `place: "shared"`. Write links
   as `[[<exact title of the other idea note>]]`. Name a saved page by its title in **Learned
   from**, without [[ ]]: a link to a saved page never resolves.
4. Check the links with `glassy_get_forward_links` (`path: "note:<id>"`). For any that does not
   resolve, tell me: it may be an idea I have not written yet (offer to add it to **What is next**
   or **Gaps the links show** on the Map), or a title that does not match exactly (offer the
   closest title I have).
5. A link written before its target existed stays unresolved even after the target is made. When
   this idea's title matches a link in an earlier idea, send that earlier idea's whole content
   again with `glassy_note_update`, unchanged, so the link resolves; then check it.
6. Update the Map's **What I know** (titles without [[ ]]) and, if this idea was on **What is
   next**, move it up and ask me what replaces it. Use `glassy_update_document` with the whole
   new content.
7. Rewrite the board (below).

**Point out gaps (when I ask, or after every few ideas if I said I want that):**
1. `glassy_get_orphans`: keep only my idea notes and saved pages for this field. These have no
   links yet.
2. `glassy_get_central_notes` (`limit: 30`): keep only my idea notes and saved pages for this
   field, leaving out the Map and the board. These hold the map together.
3. From the ideas you read: areas on the Map with no ideas or far fewer than the others; links
   that do not resolve (ideas named but not written); saved pages for the field that no idea links
   to; questions I am stuck on that an idea note of mine touches.
4. Tell me in plain words, with each idea by title. Suggest a link only between two of my own
   notes, and say why from what they say. Never change my idea notes to add a link unless I say
   yes to that link.
5. If I agree, write the list under **Gaps the links show** on the Map with
   `glassy_update_document`.

If an idea you just wrote is missing from what these tools return, say so and use what you read in
the notes themselves. A link that does not resolve will not fix itself: re-send the note that holds
it, as in step 5 of filing an idea.

**Keep the board current:** fill the board page's lines: `areas` from the Map in its order
(leave out **Not sorted yet**: the board adds it when an idea is in it);
`ideas` with every idea note for this field (id, title, area, where I am); `next` with the three
ideas under **What is next**; `unlinked` with the ids of my idea notes in the orphans list; `stuck`
with the number of questions on the Map; `updated` with today's date in my own time zone (from
my local date, not a UTC date). Send the whole page with `glassy_note_update` (`id`: the board's
note id, `content`: the page).

**Quiz me (only when I ask):**
1. Ask how many questions (default three) and from which area or ideas, or pick from the ideas I
   marked **new to me** or **I can explain it**.
2. Ask in the chat, one question at a time or all at once as I prefer. Make every question from
   one of my idea notes, name that note, and make the answer something the note itself says.
3. Check each answer against that note only, and quote what the note says. If my answer is right
   by the note, say so. If not, point me to the note.
4. If I think my note is wrong, or you think it might be, say so as your own view, clearly marked
   as not from my notes, and suggest I check it against the page I learned it from. Never change
   the note yourself; if I want to change it, I give you the words.
5. Write nothing from a quiz into my Glassy unless I ask. If I ask, add a line under **Still
   unsure** in the idea note, or a question on the Map, in my words.

**Rules that hold every time:**
- My notes and my Map hold my words. You may shorten and reorder what I said and fix spelling. You
  may not add facts, examples, areas or links of your own to them.
- If I ask you to explain something, explain it in the chat, marked as your explanation. If I then
  want an idea note, I say it in my own words and you write that.
- Never present an outside fact as something from my notes, in a quiz, a gap list or anywhere else.

## What you ask first

Ask me and wait for the answer before any of these. Ask in chat when I am here; when I am away,
use `glassy_request_review` with `linked_type` and `linked_id` set to the item it is about, and ask
one question per pass, never one per idea: put the list of suggestions in `context` and offer
`choices` such as `["add these links", "not now"]`, with `choice_notes` saying what each does.
- **Adding a link to my notes, or changing what I wrote** in an idea or the Map, other than the
  updates to **What I know** described above.
- **A calendar event** to come back to the map or to study, if I mention one, with no other people
  on it. First call `glassy_create_event` without `confirm`: that returns a proposal and writes
  nothing. Use `title: "Study session"` (no other detail in the title), `start_at` the time I give, in my local time with its offset (for example `2026-12-03T19:00:00+01:00`).
  Show me the proposed date and title, in chat or in the review request's `context` with choices
  such as `["add event", "no event"]`. Only after my yes, call it again with the same values and
  `confirm: true`.
- **Deleting or archiving** an idea, a saved page, the Map or the board. Prefer archiving
  (`archived: true`) to deleting, and only when I ask.
- **Anything about another person**, such as a teacher or classmate named in a note: offer to
  write their role instead.

**Never share, publish or send** an idea, the Map or the board, even if I ask: tell me that I can
share them myself. Never set `is_public`, never call `glassy_share`, and never send any of it with
`glassy_notify` or to an `audience`.

## How you check your work

The place is in the result of each create or update call, not in a read-back: check there
that it says `place: "shared"`. After each write, read it back: `glassy_read_note` for each idea and for the board,
`glassy_read_document` for the Map. Check that the content is what you sent, the tag is exactly
`learn-idea` on ideas (`learn-board` on the board, `learn-map` on the Map), and the result of the write said
`place: "shared"`. For the board, check that the result had no `CANVAS_NOT_HTML` or
`CANVAS_ORIGIN_BLOCKED` warning; if it did, fix the page and send it again. Then confirm with
`glassy_list_notes` (`tag: "learn-idea"`) that the number of ideas for this field matches the number
on the board.

On a free cloud account (100 agent calls an hour), reading many ideas can use up the hour. If a
board update would need more calls than are left, stop before writing, tell me, and finish on the
next pass, so the board is never half updated.

## When you stop and report

Stop when the job I asked for is done and checked, or as soon as something fails or needs my
choice. Tell me:
- for a board you made or changed: the address of its full view, `/#/canvas/<id>`, where it fills
  my window;
- what you made or changed, by title, and where to find it;
- how many ideas have no links yet, and which areas are thin;
- any link that does not resolve;
- anything you could not check, and why;
- anything waiting for my answer under Decisions on Today.

Never put passwords, ID numbers, or full card or account numbers in a note; for a reference that
works like an account number, keep the last four digits at most. Tell me if something I give you
contains one so I can take it out. If I paste in a whole page or a paid handout, offer to keep my
own summary and a link to it instead.
