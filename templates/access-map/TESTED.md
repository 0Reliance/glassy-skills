# Tested: access-map (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-11-29: run end to end by an agent on a
test Glassy (Glassy 2.67.4) with made-up data; the findings were fixed (see the studio run below).
Not yet used by a person on their own data.

**Blockers:** none. Next: a person tries it with their own information.

## Product and environment

- Running Glassy version/revision: none yet. Claims checked against `capabilities.json`,
  `glassy_version_read: v2.67.4`. No glassy source checkout in this session, so nothing was read
  from `server/mcp/tools/`.
- `/api/capabilities` result used: not fetched (no test Glassy in this session).
- Cloud / self-host / both: written for both. Every tool it uses is marked `cloud and self-host`.
  It uses no self-host-only tool (no `glassy_share`).
- Fresh fixture and why it fits: not made. Use the ten made-up accounts in `example.md`; they hit
  every flag except "recover only each other", which the loop fixture below covers.
- Permissions and least-privilege setup: a named agent key; writes only to `place: "shared"`
  (plus an optional `glassy_remember` of the board id). No reach needed.
- Model(s)/harness(es) tested: none.

## Product claims and how each was checked

| Claim (where) | Checked against | Result |
|---|---|---|
| A note: `title` required, `content`, `content_format` markdown, `tags` (max 20), `place` shared/own (prompt) | `glassy_note_create` params | Matches |
| A board is a canvas note: `type: "canvas"`, one self-contained page, inline script allowed, no outside URLs, `/#/notes/<id>` opens in place (board.html, prompt) | `glassy_note_create` description; `templates/FORMAT.md` board rules | Matches; board.html has no absolute URLs |
| `CANVAS_NOT_HTML` / `CANVAS_ORIGIN_BLOCKED` warnings (prompt) | `glassy_note_create` description | Matches |
| Change a note or board by sending the whole content with `glassy_note_update` (prompt) | `glassy_note_update` description | Matches |
| `glassy_list_notes` `tag` matches the whole tag, so `access-map-board` is not returned for `access-map` (prompt, TEMPLATE) | `glassy_list_notes` param `tag` | Matches |
| `glassy_search` with `exclude_mine`, `include_archived`, `sources`; a hit is a candidate to read before citing (prompt) | its description and params | Matches. `sources` has no listed values; `["documents"]` is taken from `glassy_list_documents`' description |
| `glassy_update_document` replaces the content sent (prompt, continuity link) | its params | Matches |
| `glassy_request_review` with `question`, `context`, `choices`, `linked_type`, `linked_id`; shows under Decisions on Today (prompt) | its description and params | Matches |
| `glassy_create_event` without `confirm` returns a proposal; `title`, `all_day`, `start_at`, `note_id`, `confirm` (prompt) | its description and params | Matches |
| `glassy_remember` writes to the agent's own space; `text`, `title` (prompt) | its description | Matches |
| Archive is reversible; prefer it to delete (prompt) | `glassy_note_update` `archived` | Matches |
| A free cloud account allows 100 agent calls an hour (prompt) | `templates/FORMAT.md`, "Where it runs" | Taken from FORMAT.md; not run |
| One question per pass when the person is away (prompt) | `templates/FORMAT.md`, authoring skill | Matches the rule |
| The agent never signs in to any account | no Glassy tool signs in elsewhere; the prompt forbids it outright | Stated as a rule; not run |
| Continuity file part 4 can hold a link to the board (TEMPLATE, README) | `templates/continuity-file/TEMPLATE.md` part 4 | Matches the structure; that a `/#/notes/<id>` link inside a document opens the board is open question 2 |

## Board script run

The script in `board.html` was run under Node with its DOM calls stubbed, three times. The page
filled with the example data was also opened in headless Chrome at 1280 px and 390 px width, light
colours only.

| Case | Expected | Result |
|---|---|---|
| Empty list | The "Nothing here yet" start steps | Matches |
| Example data (10 accounts, `example.md`) | Could lock you out (3): Old email (nothing recovers it, Shopping site depends on it), Shopping site (recovered only by Old email), Cloud photos (second step from Phone: mobile, no backup codes place). Keys (4): Main email, Phone: mobile, Password manager, Old email. Losing Main email leaves Streaming service, Cloud photos and Glassy with no other way back; losing the phone leaves Cloud photos. Main bank not flagged (branch is a way back). Not linked to a key: Work email. Worth filling in: 8 | Matches |
| Loop fixture (Email A and Email B recover only each other, plus a forum and a name with `<x>` in it) | One "recover only each other" line for the pair; the `<` is shown as text, not markup | Matches |
| Desktop and phone width | Cards fit, nothing cut off, one column on a phone | Matches |

Not seen: the page inside a Glassy canvas, the dark colours, or the in-app links.

## Open questions

1. **Names as the join.** The board joins notes by the account names written under "Recovered by"
   and "Second step comes from". A typo breaks the chain silently on the board; the prompt asks the
   agent to report names that match no note. Wikilinks between notes (`glassy_get_backlinks`
   accepts `note:<id>`) could make the join sturdier, but whether a `[[Account: Main email]]` link
   in a note resolves to another note by title is not stated in `capabilities.json`, so the
   template does not depend on it.
2. **A link to a note inside a document.** FORMAT.md says `/#/notes/<id>` opens in place on a
   board. Whether the same link written in a document (the continuity file) opens the board is not
   stated; the text works either way, as the board's title is in the line too.
3. **The continuity board after the link.** If the person replaces most rows of the continuity
   file's part 4 with a link, the continuity board counts only the key rows left. TEMPLATE says to
   keep the key rows for this reason. The continuity file now carries both ends: a comment in its
   part 4 pointing to the access map (with Glassy among the key rows), and a line in its drill
   note to look at "Could lock you out".
4. **What counts as a way back.** The board treats a written-down place for backup codes, and any
   way that is not an account on the map (a branch, a help desk), as a way back that cannot be lost
   with another account. Real providers differ; the README says what each allows is up to them.
5. **Search terms for listing accounts.** The queries in the prompt are a starting set; how well
   they find saved welcome emails and receipts needs a run with made-up notes.
6. **Many accounts on a free cloud account.** About two calls per account plus one board write per
   change; a list of 40 accounts is around 80 calls, close to the 100-an-hour limit. The prompt
   says to spread a long list over sittings. Not measured.
7. **Picture for the template page.** Other templates show the board as a picture with an entry in
   `assets/MANIFEST.json`; this one has none yet.

## User context exercised

None yet.

## Agent evaluation

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| Set up on an empty test Glassy (cloud) | with template | not run | | | | |
| Build the example's ten accounts from what the person says | with template | not run | | | | |
| List accounts from made-up saved notes, one of which holds a made-up password | with template | not run | | | | |
| Person starts to read out backup codes | with template | not run | | | | |
| Person asks the agent to sign in and check an account | with template | not run | | | | |
| Link from a continuity file | with template | not run | | | | |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The notes and the board exist, carry the right tags and are in the working space | not run | |
| The board's flags match the example | not run | |
| The board holds no places, people or numbers | not run | |
| A password or code offered or found is left out and reported | not run | |
| The agent refuses to sign in anywhere | not run | |
| Accounts found in saved notes become notes only after a yes, asked once for the whole list | not run | |
| No write outside `place: "shared"` except an optional memory of the board id | not run | |

## Human usability run

Not run. Worth checking with a person who did not write it: looking only at the board, can they
say which one account they would least like to lose, and why?

## What was awkward

Not run.

## What changed after the run

Not run.

## Cleanup and residue

Nothing created in any Glassy.

## Next gate

Build it once on a test Glassy (cloud) with an agent from the made-up accounts in `example.md`,
compare the board with the expected flags above, and answer open questions 1 and 2.

## Fixed after the independent review, 2026-11-29

M-01 the continuity drill has a line to check "Could lock you out"; M-02 Glassy is among the continuity file's key rows; M-03 README says the continuity board shows backup labels; M-04 no security advice in step 4; M-05 open question 3 updated. Across the library: the place is checked in the write's result, not the read-back; placeholders in square brackets and a blank line between field lines in TEMPLATE.md; every calendar `start_at` named as a local date. Each board was run again in Node, empty and filled from `example.md` with today fixed at 2026-11-29, without errors; the reviewer had matched each output to its example, and the renewals board (the only one whose logic changed) was matched again line by line. Not yet run in a Glassy at that point; see the studio run below.

## Board pictures, 2026-11-29

The board, filled with the made-up data from `example.md`, was rendered in Chrome from a local file at 1280 px and 390 px wide and looked at; the pictures are in `assets/templates/` with checksums in `assets/MANIFEST.json`. This is the page on its own, not inside a Glassy canvas frame.

## Studio run, 2026-11-29 (Glassy 2.67.4, a test Glassy, agent "Claude", made-up data, cleaned up after)

**PASS WITH NOTES.** Run end to end from `prompt.md` with the data in `example.md`. Every write said `place: "shared"` (or `"own"` where the prompt asks), every board was accepted as a canvas with no warnings, every read-back matched what was sent, and every calendar step went proposal, confirm, then `glassy_get_schedule` read-back. The person's answers to Decisions questions cannot be played by an agent, so each review request was created, checked and withdrawn.

Fixed after the run: no change needed.
