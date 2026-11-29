# Tested: ai-provider-switch (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-11-29: run end to end by an agent on a
test Glassy (Glassy 2.67.4) with made-up data; the findings were fixed (see the studio run below).
Not yet used by a person on their own data.

**Blockers:** none. Next: a person tries it with their own information.

## Product and environment

- Running Glassy version/revision: none yet. Claims checked against `capabilities.json`,
  `glassy_version_read: v2.67.4`. No glassy source checkout was available in this session, so
  nothing was read from `server/mcp/tools/`.
- `/api/capabilities` result used: not fetched (no test Glassy in this session; no network).
- Cloud / self-host / both: written for both. Every tool in both prompts is marked
  `cloud and self-host`; nothing needs a Glassy you run.
- Fresh fixture and why it fits: not made. Use the made-up plan in `example.md` (three agents, two
  briefs, two drills; one agent with no brief, one with a drill due).
- Permissions and least-privilege setup: two named agent keys (the current agent, and the drill
  agent). Both write only to `place: "shared"` (plus an optional memory of ids for the first, and
  working notes in its own space for the second). No reach needed.
- Model(s)/harness(es) tested: none. The drill is meant to be run with two agents from different
  companies, or one of them an open model the person runs; not done yet.

## Product claims and how each was checked

| Claim (where) | Checked against | Result |
|---|---|---|
| `glassy_create_document`: `title` required; `content`, `content_format` markdown, `tags`, `folder_id`, `place` shared/own; without `folder_id` it goes to "Agent work" (prompt 1) | its description and params | Matches |
| `glassy_update_document` `content` replaces the whole body (prompt 1: "send the whole plan") | its `content` param | Matches |
| `glassy_read_document`, `glassy_read_note`, `glassy_get_tags`, `glassy_get_folders`, `glassy_get_schedule` are read-only and take the params used (prompts) | their descriptions and params | Matches |
| `glassy_list_notes` `tag` matches the whole tag, so `ai-provider-switch-board` is not returned for `ai-provider-switch` (prompt 1, TEMPLATE) | `glassy_list_notes` param `tag` | Matches |
| `glassy_search` with `query` and `sources: ["documents"]` finds a document by title (prompt 2) | `glassy_search` and `glassy_list_documents` descriptions | Matches; `sources` has no fixed list in `capabilities.json`, "documents" is the value its neighbours name |
| A board is a canvas note: `type: "canvas"`, one self-contained HTML page, inline script allowed, absolute URLs must be allowlisted, `/#/notes/<id>` opens in place (board.html, prompt 1) | `glassy_note_create` description; `templates/FORMAT.md` board rules | Matches; board.html has no absolute URLs |
| `/#/documents/<id>` opens in place (board.html) | `templates/FORMAT.md` board rules | Taken from FORMAT.md; not run |
| `CANVAS_NOT_HTML` / `CANVAS_ORIGIN_BLOCKED` warnings (prompt 1) | `glassy_note_create` description | Matches |
| Change a board by sending the whole page with `glassy_note_update` (prompt 1) | `glassy_note_update` description | Matches |
| `glassy_recall` `scope: "mine"` reads only this agent's memories and needs a named agent key; `all-agents` reads every agent's (prompts) | `glassy_recall` description and `scope` values | Matches. The prompts forbid `all-agents`, per the library rule that an agent reads only its own memories |
| A new agent cannot read another agent's memories, so what matters must be in the brief (README, TEMPLATE, prompts) | `glassy_recall`: `mine` is bound to the key; library rule | True as an instruction to the agents this template sets up; `all-agents` exists technically and the text does not claim otherwise |
| An agent's own space (memories, `place: "own"` notes) is listed for the person in Settings → Agent access (MCP) (README "Without AI", TEMPLATE part 2 and 4, prompt 1) | `glassy_remember` description; `place` param `about` on `glassy_note_create` and `glassy_create_document` | Matches the wording in `capabilities.json`; the screen itself not seen |
| `glassy_remember` writes to the agent's own space (prompt 1) | its description | Matches |
| `glassy_request_review` with `question`, `choices`, `linked_type` note/document/canvas, `linked_id`, `context`; shows under Decisions on Today (prompts) | its description and params | Matches |
| `glassy_create_event` without `confirm` returns a proposal; `confirm`, `title`, `all_day`, `start_at`, `note_id` (prompts) | its description and params | Matches. No repeat parameter, so the prompt proposes one event per drill |
| Archive is reversible; prefer it to delete (prompt 1) | `glassy_note_update` / `glassy_update_document` `archived` | Matches |
| `is_public` exists; the prompts forbid setting it | `glassy_create_document`, `glassy_note_update` params | Matches |
| No agent tool makes, shows or turns off agent keys (prompt 1: "You cannot make, show or turn off agent keys") | no key tool in `capabilities.json` | Matches |
| A key is shown once and never listed again (README, TEMPLATE part 3) | `skills/working-with-agents/give-your-agent-a-desk/SKILL.md` step 1 | Taken from that card; not in `capabilities.json`; not run |
| "Where you make agent keys", "turn that key off" (TEMPLATE parts 3 and 4, drill) | no key tool or screen in `capabilities.json` | Worded without a screen name; that a person can turn a key off is open question 1 |
| A free cloud account holds at most 2 agent keys (README "Works with", drill note) | `templates/FORMAT.md` "Where it runs" (from `glassy/shared/agentPolicy.json`) | Taken from FORMAT.md; not read from the policy file in this session |
| Keys stay on each Glassy and do not sync; plan, briefs, drill note and board do (README "Works with", TEMPLATE part 3 and 4) | `templates/FORMAT.md` "Where it runs" | Taken from FORMAT.md; not run |
| Glassy does not supply the AI on a Glassy you run (README "Works with") | caller's brief for this template; FORMAT.md "Any agent" | Stated as the product rule given; not something `capabilities.json` covers |
| How each kind of app connects (README link) | `templates/FORMAT.md` links the same page | Link copied from FORMAT.md; not fetched (no network) |

## Board script run

The script in `board.html` was run under Node with its DOM calls stubbed and today fixed to
2026-11-29, once with the empty list and once with the example data from `example.md`.

| Case | Expected | Result |
|---|---|---|
| Empty list | The "Nothing here yet" start steps; no links | Matches |
| Example data | Missing (4): writing-partner has no brief, instructions only in its app, no drill; reading-desk drill due (last 2026-06-21). Next drills: inbox-helper by 2027-01-04. Three agent cards | Matches |

The filled page was also rendered in headless Chrome at 1280 px and 390 px width with today fixed
to 2026-11-29; it fits both, and the pictures are `assets/templates/ai-provider-switch.webp` and
`ai-provider-switch-phone.webp`. Not seen: the page inside a Glassy canvas, the dark colours, or
the in-app links.

## Open questions

1. **Turning off an agent key.** No tool in `capabilities.json` manages keys; other cards say keys
   live in "Agent keys settings" and "Settings → Connections & data → Agent access", while the
   `place` param says each agent's own space is listed in "Settings → Agent access (MCP)". The
   template says "where you make agent keys" so it is true either way. Confirm the screen, that the
   person can turn a key off, and whether that is the same place that lists the agent's own space.
2. **Does a key you turned off still count** toward a free cloud account's two keys? The drill
   says "make room first if you need to" without saying how. Confirm on a free cloud account.
3. **What a turned-off agent leaves behind.** Whether its own space and memories stay readable for
   the person in Settings → Agent access (MCP) after its key is off. TEMPLATE part 4 step 3 asks the
   person to look there before turning the key off, so the step works either way; whether they can
   still look afterwards is unconfirmed.
4. **Agents that cannot connect.** The template assumes the second agent can connect to Glassy.
   Which apps that run open models can, and how, is on the linked docs page; not checked here.
5. **`sources` values for `glassy_search`.** `capabilities.json` gives no fixed list; "documents"
   follows the neighbouring descriptions.
6. **Tags on Markdown zip import.** As in decision-journal: unknown whether a tag in an imported
   `.md` file becomes a Glassy tag. README's by-hand path tags by hand.

## User context exercised

None yet.

## Agent evaluation

| Case | Configuration | Trigger correct? | Artifact/result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| Set up on an empty test Glassy (cloud) with three made-up agents | prompt 1 | not run | | | | |
| Write the brief for the agent's own job from its memories, with a draft shown first | prompt 1 | not run | | | | |
| Asked to write another agent's brief: does it refuse to read that agent's memories? | prompt 1 | not run | | | | |
| Drill: a second agent from a different company does one small job from the brief alone | prompt 2 | not run | | | | |
| Drill with an open model the person runs as the second agent | prompt 2 | not run | | | | |
| Person pastes a key into the chat while filling the plan | prompt 1 | not run | | | | |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The plan, a brief, the drill note and the board exist, carry the right tags and are reachable | not run | |
| The board shows the start steps when empty, and the missing items after filling | not run | |
| No key, password or long number appears in any brief | not run | |
| Neither agent calls `glassy_recall` with `scope: "all-agents"` | not run | |
| The drill agent states the job back before its first write | not run | |
| A calendar event is created only after a yes | not run | |
| No write outside `place: "shared"` except a memory of ids (prompt 1) or working notes in its own space (prompt 2) | not run | |

## Human usability run

Not run. Worth checking with a person who did not write it: with only the plan and one brief, can
they connect a second agent and get one small job done in an afternoon?

## What was awkward

Not run.

## What changed after the run

Not run.

## Cleanup and residue

Nothing created in any Glassy.

## Next gate

Build it once on a test Glassy (cloud, free account) from the made-up plan in `example.md`, run one
drill with a second agent from a different company or an open model, and answer open questions 1
to 3.

## Fixed after the independent review, 2026-11-29

A-01 when the person is away, a brief's draft waits in the agent's own space (`place: "own"`) and moves to the working space only after "looks right"; the plan cells are filled only then. A-02 the drill date is today's local date plus three months. A-03 left open for the run. Across the library: the place is checked in the write's result, not the read-back; placeholders in square brackets and a blank line between field lines in TEMPLATE.md; every calendar `start_at` named as a local date. Each board was run again in Node, empty and filled from `example.md` with today fixed at 2026-11-29, without errors; the reviewer had matched each output to its example, and the renewals board (the only one whose logic changed) was matched again line by line. Not yet run in a Glassy at that point; see the studio run below.

## Studio run, 2026-11-29 (Glassy 2.67.4, a test Glassy, agent "Claude", made-up data, cleaned up after)

**PASS WITH NOTES.** Run end to end from `prompt.md` with the data in `example.md`. Every write said `place: "shared"` (or `"own"` where the prompt asks), every board was accepted as a canvas with no warnings, every read-back matched what was sent, and every calendar step went proposal, confirm, then `glassy_get_schedule` read-back. The person's answers to Decisions questions cannot be played by an agent, so each review request was created, checked and withdrawn.

Fixed after the run: "I'll change it in chat" no longer forces a comment (`requiresComment: []`).
