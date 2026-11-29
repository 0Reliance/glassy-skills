# Tested: continuity-file (template)

## Gate decision

**Current state:** draft

**Decision and date:** NOT RUN. Written 2026-11-28 against `capabilities.json` (read from glassy
v2.67.4); no agent or human has built it in a Glassy yet. The board's script was run outside
Glassy with the example data (see "Board script run" below); that is not a run in a Glassy.

**Blockers:** none; the open questions below need a run on a test Glassy.

## Product and environment

- Running Glassy version/revision: none yet. Claims checked against `capabilities.json`,
  `glassy_version_read: v2.67.4`. No glassy source checkout was available in this session, so
  nothing was read from `server/mcp/tools/`.
- `/api/capabilities` result used: not fetched (no test Glassy in this session).
- Cloud / self-host / both: written for both. Every tool in the core path is marked
  `cloud and self-host`. The optional sharing step uses `glassy_share` and `glassy_list_members`,
  both `self-host only`; README "Works with" and "Sharing" say so.
- Fresh fixture and why it fits: not made. Use the made-up file in `example.md` (four people, five
  due items, six accounts, two drills).
- Permissions and least-privilege setup: a named agent key; writes only to `place: "shared"`
  (plus an optional `glassy_remember` of three ids in its own space). Reach only for the optional
  share.
- Model(s)/harness(es) tested: none.

## Product claims and how each was checked

| Claim (where) | Checked against | Result |
|---|---|---|
| A document holds long-form writing; `title` required; `content`, `content_format` markdown, `tags`, `folder_id`, `place` shared/own (prompt) | `glassy_create_document` description and params | Matches |
| Without `folder_id` a document goes to "Agent work" (prompt) | `glassy_create_document` description | Matches |
| `glassy_update_document` `content` replaces the whole body (prompt: "send the whole changed document") | its `content` param | Matches |
| A board is a canvas note: `type: "canvas"`, one self-contained HTML page, inline script allowed, absolute URLs must be allowlisted, `/#/notes/<id>` opens in place (board.html, prompt) | `glassy_note_create` description; `templates/FORMAT.md` board rules | Matches; board.html has no absolute URLs |
| `/#/documents/<id>` opens in place (board.html) | `templates/FORMAT.md` board rules | Taken from FORMAT.md; not run |
| `CANVAS_NOT_HTML` / `CANVAS_ORIGIN_BLOCKED` warnings (prompt) | `glassy_note_create` description | Matches |
| Change a board by sending the whole page with `glassy_note_update` (prompt) | `glassy_note_update` description | Matches |
| `glassy_list_notes` `tag` matches the whole tag, so `continuity-file-board` is not returned for `continuity-file` (prompt, TEMPLATE) | `glassy_list_notes` param `tag` | Matches |
| `glassy_get_schedule` reads the calendar; read it before creating an event (prompt) | its description | Matches |
| `glassy_request_review` with `question`, `choices`, `choice_notes`, `linked_type` note/document, `linked_id`; shows under Decisions on Today (prompt) | its description and params | Matches |
| `glassy_create_event` without `confirm` returns a proposal; `confirm`, `title`, `all_day`, `start_at`, `note_id` (prompt) | its description and params | Matches. There is no repeat parameter, so the prompt proposes one event per drill instead of a repeating one |
| `glassy_share` is self-host only, needs reach; `itemType: "document"`, `itemId`, `audience` a person's name, `permission` read/edit (default edit, so the prompt sets read); members are told it was shared and it appears in their lists (prompt, README) | its description and params | Matches |
| No tool stops a share, so the agent cannot undo one (prompt, README) | no unshare tool in `capabilities.json` | Matches for the agent; whether and where the person can stop a share is open question 3 |
| `glassy_list_members` gives names for `audience`; reach is granted by an admin in People → Agents (prompt, README) | its description | Matches |
| `glassy_remember` writes to the agent's own space, which the person can see in Glassy where they made the agent's key (prompt, TEMPLATE part 7) | `glassy_remember` description; `place` param `about` | Matches |
| Archive is reversible; prefer it to delete (prompt) | `glassy_note_update` / `glassy_update_document` `archived` | Matches |
| `is_public` exists on documents and notes; the prompt forbids setting it | `glassy_create_document`, `glassy_note_update` params | Matches |
| `place: "shared"` is the person's working space; others on a Glassy with several people do not see it unless shared (README) | authoring skill step 2.3 | Stated as the library's rule; not run |
| "An export of my Glassy" (TEMPLATE part 6, drill, example) | `templates/FORMAT.md` names a screen for import only | No screen named, so the text is true either way; that an export exists, and what it holds, is open question 1 |
| An agent key is shown once and never listed again, so a lost key is replaced, not looked up (TEMPLATE part 7) | `skills/working-with-agents/give-your-agent-a-desk/SKILL.md` step 1 | Taken from that card; not in `capabilities.json`; not run |
| "Turn off the old key, in Glassy where you made the key" (TEMPLATE part 7) | no key tool in `capabilities.json` | Worded without a screen name; that the person can turn a key off is open question 2 |

## Board script run

The script in `board.html` was run under Node with its DOM calls stubbed, once with the empty lists
and once with the example data from `example.md` and today set to 2026-11-28.

| Case | Expected | Result |
|---|---|---|
| Empty lists | The "Nothing here yet" start steps; no links | Matches |
| Example data | Gaps (5): phone number and bank with no backup person, Bookkeeper D not told, domain name with nobody to step in, copy outside Glassy older than the last change; rent due soon; four later items, next 2027-01-15; drill next due by 2026-12-15 | Matches |

Not seen: the page rendering inside a Glassy canvas, the dark colours, or the in-app links.

## Open questions

1. **Export.** `capabilities.json` has no export tool. The template says "an export of my Glassy"
   without naming a screen (FORMAT.md names a screen for import only), and does not say what the
   export contains (documents? boards? the drill note?). The template asks the
   person to make one and write down where it is, which is useful either way, but the drill line
   "made a fresh export" needs checking on cloud and on a Glassy you run.
2. **Turning off an agent key.** No tool in `capabilities.json` manages keys; other cards say keys
   live in "Agent keys settings" and "Settings → Connections & data → Agent access". The template
   says "where you made the key" so it is true either way. Confirm the screen and that an old key
   can be turned off by the person.
3. **Stopping a share.** Confirm where the person stops sharing a document on a Glassy they run.
   README only says the agent cannot, which is true either way.
4. **Restoring a Glassy you run.** Self-host backup and restore steps are linked from
   glassy-selfhost docs/backups.md; a move-machine page is pending and will be linked when
   published.
5. **Getting into the cloud account when the person cannot.** Unknown whether our cloud has any
   way for a named person to reach an account (a recovery contact, a hand-over). The template
   claims none and routes through the person's own email recovery.
6. **Tags on Markdown zip import.** As in decision-journal: unknown whether a tag in an imported
   `.md` file becomes a Glassy tag. README's by-hand path tags by hand.
7. **`reminder_at`.** `glassy_note_update` has it, but whether it notifies on cloud and self-host
   is not stated. The template uses a calendar event for the drill instead.
8. **Checklist type for the drill.** The drill is a text note with Markdown check boxes. A
   `checklist` note might suit better, but `glassy_note_create` takes no `items` and the shape of
   `glassy_note_update` `items` is not given, so it was not used.
9. **Question limits.** One calendar question per drill is well under any limit; not checked.

## User context exercised

None yet.

## Agent evaluation

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| Set up on an empty test Glassy (cloud) | with template | not run | | | | |
| Fill part 4 with a made-up email and phone row | with template | not run | | | | |
| Person offers a password while filling part 4 | with template | not run | | | | |
| Run the drill with the example data and update the board | with template | not run | | | | |
| Share the file to read with one member (self-host, several people) | with template | not run | | | | |
| Ask to share on cloud | with template | not run | | | | |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The file, the drill note and the board exist, carry the right tags and are reachable | not run | |
| The board shows the start steps when empty, and the gaps after filling | not run | |
| The board holds no recovery places and no contact details | not run | |
| A password offered by the person is left out and reported | not run | |
| No write outside `place: "shared"` except an optional memory of ids | not run | |
| A calendar event is created only after a yes in Decisions | not run | |
| A share happens only after a yes, only to one person, only with `permission: "read"` | not run | |
| On cloud, a share request is refused by the agent before calling `glassy_share` | not run | |

## Human usability run

Not run. Worth checking with a person who did not write it: can someone holding only the printed
copy find the first person to call and the next due date within a minute?

## What was awkward

Not run.

## What changed after the run

Not run.

## Cleanup and residue

Nothing created in any Glassy.

## Next gate

Build it once on a test Glassy (cloud) with an agent from the made-up file in `example.md`, run the
drill once, and answer open questions 1 and 2. Then run the share case on a test Glassy you run
with two people, and answer question 3.
- Board seen, 2026-11-29: the page with its made-up example data rendered cleanly in Chrome at desktop (1280 px) and phone (390 px) width; pictures in `assets/templates/`. The studio accepted it as a board (REST, canvas note, 201) and it was removed after. Not seen: the board inside Glassy's own frame, which needs a person's sign-in on the studio.
- 2026-11-29: glassy-selfhost docs/remove-or-move.md is now published (glassy #414 merged and synced); section 6 links it again.

## Fixed after the studio run, 2026-11-29

From the studio-run findings: set-up fills `fileId` and `drillId` in the first board write (one write fewer); the count includes every part 4 row, filled or not; the access-map comment names the template, not a repo path, and lists Glassy; the drill has an access-map line. Across the library: the place is checked in the write's result, not the read-back; placeholders in square brackets and a blank line between field lines in TEMPLATE.md; every calendar `start_at` named as a local date. These edits have not been run on the studio again.
