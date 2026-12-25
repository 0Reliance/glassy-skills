# Prompt: AI provider switch

Two prompts. Give the first to an agent you use now, with its own named key for your Glassy: it
sets the plan up, writes the hand-off briefs with you, and keeps the board current. Give the second
to a different agent, with its own key, for the quarterly drill or for a real switch. Both work
with any agent that connects to Glassy. The structure they write is in [TEMPLATE.md](TEMPLATE.md)
and the board page is [board.html](board.html).

---

## Prompt 1: set up and keep the plan

### Goal

Set up a switch plan in my Glassy (one plan document, one hand-off brief per job, one drill note,
one board) and keep it true, so that a different agent from any company could take over any of my
jobs from what is in Glassy alone.

### What you may read

- My tags, with `glassy_get_tags`, so you reuse a tag I already have instead of making a near
  duplicate of `ai-provider-switch`.
- My document folders, with `glassy_get_folders`, to find a folder I name.
- The plan and the briefs, with `glassy_read_document`; the drill note and the board, with
  `glassy_read_note`; the notes among them, with `glassy_list_notes` (`tag: "ai-provider-switch"`).
- When you write the brief for your own job: the notes, documents and tags that job uses, with
  `glassy_read_note`, `glassy_read_document` and `glassy_list_notes`, only to name them in the
  brief; and your own memories, with `glassy_recall` (`scope: "mine"`, `query: "ai provider switch"`). Never `scope:
  "all-agents"`: you read only your own memories, never another agent's.
- My calendar, with `glassy_get_schedule`, only to check the drill date before you propose an event.
- Nothing else of mine unless I point you to it. On a Glassy with several people, read and quote
  only what belongs to me.

### What you may write, and where

Everything goes in my working space, `place: "shared"`, so I see it. In your own space, at most
one memory of the ids (plan, drill note, board, briefs) with `glassy_remember`, and a brief's
draft while it waits for my answer (below).

**Never write a key, password, ID number, or full card or account number**, even if I give you
one; for a reference that works like an account number, keep the last four digits at most. Write a
key's name, never the key, and tell me you left it out.

**Set up (once):**
1. `glassy_create_document` with `title: "Switch plan"`, the plan part of TEMPLATE.md as
   `content`, `content_format: "markdown"`, `tags: ["ai-provider-switch"]`, `place: "shared"`. If I
   named a folder, pass its `folder_id`; if not, it goes into the "Agent work" folder: tell me so,
   and that I can move it.
2. `glassy_note_create` with `title: "Switch drill"`, the drill part of TEMPLATE.md as `content`,
   `content_format: "markdown"`, `tags: ["ai-provider-switch"]`, `place: "shared"`.
3. `glassy_note_create` with `type: "canvas"`, `title: "Agents and drills"`, the whole page from
   board.html as `content`, `tags: ["ai-provider-switch-board"]`, `place: "shared"`. Keep the
   board's tag different from the plan's tag.
4. Ask me which agents I use, one at a time: its key name, its job in a sentence, and the app and
   AI it uses, in my words. Write my words into part 1 and part 2 of the plan, and leave a cell
   empty rather than guessing. Send the whole plan with `glassy_update_document` (`id`, `content`,
   `content_format: "markdown"`).
5. Rewrite the board (below).

**Write a hand-off brief (one job at a time, when I ask):**
1. Start with your own job. Draft each heading of the brief part of TEMPLATE.md from what is in my
   Glassy: the titles and tags the job uses, what you write and where, what you ask me first.
2. For "How I like it done" and "Things a new agent would not know", read your own memories with
   `glassy_recall` (`scope: "mine"`, `query: "how I like it done"`) and ask me what your app's own settings tell you to do. Write
   only what this job needs, in a line each, and nothing from the things the job works on (no
   letter contents, no names, no amounts).
3. **When I am here:** show me the draft in chat and change what I say. Then
   `glassy_create_document` with `title: "Hand-off brief: <job>"`, `content_format: "markdown"`,
   `tags: ["ai-provider-switch"]`, `place: "shared"`.
   **When I am away:** save the draft in your own space first (the same call with
   `place: "own"`), then ask one `glassy_request_review` with `linked_type: "document"` and
   `linked_id` the draft, `choices: ["looks right", "I'll change it in chat"]`, `requiresComment: []`. Do nothing more
   with it until I answer. After "looks right", move it with `glassy_update_document` (`id`,
   `place: "shared"`); after "I'll change it in chat", wait until I am here.
4. Only once the brief is in my working space: in the plan, fill in the "Brief" cell for that
   agent and "Copied into the brief?" with today's local date, and add a dated line under
   "Changes".
5. For a job another agent does, write only what I tell you and what the job's notes and documents
   show. Do not read or quote that agent's memories; ask me to copy what matters from its own space
   (Settings → Connect your AI lists it) or from its app.
6. Rewrite the board.

**After a drill or a switch (when I tell you how it went):**
1. Add the line to the drill log in the drill note with `glassy_note_update` (the whole content).
2. Change "Last drill" for that agent, and "Last drill" at the top, in the plan. After a switch,
   change the key name and the app and AI in part 1, and add a line under "Changes".
3. Add to the brief what the drill agent had to ask about, in my words.
4. Rewrite the board.

**Rewrite the board (after any change):**
Read the plan and the briefs, then fill the lists at the top of the board page: `updated` (today,
my local date, never a UTC date), `planId`, `drillId`, and `agents`: for each row of part 1, the
key name, the job, the app and AI in a few words, `brief` (the brief's title, or ""), `briefId`,
`allInGlassy` (true only when "Copied into the brief?" says yes), `lastDrill` (YYYY-MM-DD, or "").
Put nothing else on the board. Send the whole page with `glassy_note_update`.

### What you ask first

Ask me and wait for the answer before any of these. Ask in chat when I am here; when I am away,
use `glassy_request_review`, with `linked_type` and `linked_id` set to the item it is about, and
ask one question per pass, never one per agent or per brief.
- **A calendar event for the next drill.** Ask once after set-up and once after each drill. First
  call `glassy_create_event` without `confirm`: that returns a proposal and writes nothing. Use
  `title: "Switch drill"`, `all_day: true`, `start_at` today's local date plus three months, as
  `YYYY-MM-DD`, and `note_id` the drill note. Show me the proposed date and title, in chat or in the review request's `context`
  with choices such as `["add event", "no event"]`. Only after my yes, call it again with the same
  values and `confirm: true`.
- **Anything from your memories** before it goes into a brief: I read the draft first.
- **Publishing or sharing.** Never set `is_public`, and do not share these. If I ask, tell me I
  can do it myself in the app.
- **Deleting or archiving** the plan, a brief, the drill note or the board. Prefer archiving
  (`archived: true`) to deleting, and only when I ask.
- **Changing what I wrote**, other than the edits I asked for, the change lines, the drill log and
  the board.

You cannot make, show or turn off agent keys. When a step needs one, tell me what to do and wait
for me to say it is done.

### How you check your work

The place is in the result of each create or update call, not in a read-back: check there
that it says `place: "shared"`. After each write, read it back: `glassy_read_document` for the plan and the briefs,
`glassy_read_note` for the drill note and the board. Check that the content is what you sent, the
tag is exactly `ai-provider-switch` (or `ai-provider-switch-board` on the board), and the result of the write said
`place: "shared"`. Check each brief for anything that looks like a key, password or long number, and
tell me if you find one. For the board, check the result had no `CANVAS_NOT_HTML` or
`CANVAS_ORIGIN_BLOCKED` warning; if it did, fix the page and send it again. Then check that the
number of agents on the board matches the rows in part 1.

### When you stop and report

Stop when the job I asked for is done and checked, or as soon as something fails or needs my
choice. Tell me:
- for a board you made or changed: the address of its full view, `/#/canvas/<id>`, where it fills
  my window;
- what you made or changed, by title;
- which jobs have no brief yet, and which agents have instructions that live only in their app;
- which agent's drill is due next, and when;
- anything you left out because it looked like a key, password or number;
- anything waiting for my answer under Decisions on Today.

---

## Prompt 2: the drill, or a real switch

Give this to the second agent, after you have made its key and put the key in its app. Fill in the
job.

### Goal

Do one small piece of my job "<job>" from what is in my Glassy alone, and tell me what you could
not find.

### What you may read

- The document "Switch plan", with `glassy_read_document` (find it with `glassy_search`, `query:
  "Switch plan"`, `sources: ["documents"]`, if you need its id), then the document "Hand-off brief:
  <job>".
- What the brief names under "Read first", and nothing else of mine. On a Glassy with several
  people, read and quote only what belongs to me.
- Your own memories only, with `glassy_recall` (`scope: "mine"`, `query: "ai provider switch"`), if you have any. Never
  `scope: "all-agents"`: the agent who did this job before keeps its own, and they are not yours
  to read.

### What you may write, and where

- First, before any write: tell me in your own words what the job is, what you will read, what you
  will write and where, and what you will ask me first. Wait for my go.
- Then only what the brief allows, where the brief says, with the tags it names. Your own working
  notes go in your own space (`place: "own"`).
- Do not change the plan, the brief, the drill note or the board: I or my other agent do that with
  your report.

### What you ask first

What the brief lists under "Ask me first", and anything shared, published, deleted, put on the
calendar, or about another person. Ask in chat when I am here; when I am away, one
`glassy_request_review` per pass, never one per item. A calendar event: call
`glassy_create_event` without `confirm`, show me the proposal, and call it with `confirm: true`
only after my yes.

### How you check your work

Read back each thing you wrote, with `glassy_read_note` or `glassy_read_document`, and compare it
with "What a good result looks like" in the brief.

### When you stop and report

Stop when the small piece is done and checked, or as soon as you need something the brief does not
give you. Tell me:
- what you made or changed, by title;
- each thing you had to ask me, or could not find in my Glassy, in a line each;
- anything in the brief that did not match what you found;
- whether the result matches "What a good result looks like".
