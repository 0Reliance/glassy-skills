# Tested: bring-questions-keep-answers

## Gate decision

**Current state:** draft · **NOT RUN** · HOLD (not published)

**Decision and date:** 2026-11-28 — HOLD as a draft. Tool names and parameters were checked against the repository's `capabilities.json` only. No glassy source checkout was available, so no tool source file was read, and nothing was run on a live Glassy or with a participant.

**Blockers:** none recorded; every evidence lane is outstanding. The open questions below must be answered by a run before the card moves past draft.

## Product and environment

- **Running Glassy version/revision:** none used.
- **`/api/capabilities` result used:** none. The repository's `capabilities.json` (55 tools) was the only product source.
- **Cloud / self-host / both:** both claimed. Every tool the card and prompt name is marked `cloud and self-host` in `capabilities.json`; none is self-host only or needs Obsidian. Neither environment exercised.
- **Fresh fixture and why it fits:** not created. A fixture needs a test Glassy with an empty questions note, one earlier made-up appointment document ("Appointment – 2026-10-02 – clinic follow-up") and a named agent key. Use made-up data only: a neutral complaint (for example "recurring headaches"), a made-up medicine name and dose, no real names.
- **Permissions and least-privilege setup:** not exercised. The agent needs to read and write notes and documents, read and write the calendar, and use review requests; nothing else.
- **Model(s)/harness(es) tested:** none.

## Product claims and how each was checked

| Claim in the card or prompt | Checked against | Result |
|---|---|---|
| A document can be created with title, markdown content and `place` "shared" or "own" | `capabilities.json`: `glassy_create_document` (`title` required; `content`, `content_format` markdown/html, `place` shared/own, `is_public`) | Listed |
| A document can be updated in full by id | `glassy_update_document` (`id` required, `content`) | Listed |
| A document can be read back as markdown | `glassy_read_document` (`id` required, `format` markdown/html) | Listed |
| A plain-text note can be created and updated, and pinned | `glassy_note_create` (`title` required, `content_format` includes plaintext, `place`); `glassy_note_update` (`id`, `content`, `pinned`) | Listed |
| Notes and documents can be found by meaning and by words | `glassy_search` (`query` required); `glassy_list_notes`; `glassy_list_documents` | Listed |
| The calendar can be read for a date window | `glassy_get_schedule` (`from`, `to`) | Listed |
| An appointment can be added with title, start, end, location, description | `glassy_create_event` (`title`, `start_at` required; `end_at`, `location`, `description`) | Listed |
| Without `confirm` the event call returns a proposal only and writes nothing; the prompt shows the proposal and calls again with `confirm: true` after the person's yes | `glassy_create_event` description and `confirm` param | Listed |
| The prompt sets only `content_format: "plaintext"` on the questions note and does not rely on a note type | `glassy_note_create` `type` values: text, checklist, draw, youtube, music, rss, spotify, vimeo, canvas (default text) | Listed |
| The agent can ask the person a question with choices, linked to a document, and require a comment for one choice | `glassy_request_review` (`question` required; `choices`, `linked_type` note/document/canvas, `linked_id`, `requiresComment`); `glassy_get_review`; `glassy_report_review_outcome` | Listed |
| Agent memories can be read by other agents on the same Glassy (reason for keeping health details out of memory) | `glassy_recall` description: scope "all-agents" reads every agent's memories | Listed |
| Nothing in the card needs a Glassy you run | No named tool is marked `self-host only`; `glassy_share` and `glassy_assign` (self-host only) are deliberately not used | Listed |

## Open questions (could not be answered from `capabilities.json`)

1. **Who can see `place: "shared"` on a Glassy with several people?** The authoring skill defines it as the person's working space. The card says "your own space" and "not shared" on that basis. A run on a multi-person self-hosted Glassy must confirm other members cannot read the document without a share. If they can, the prompt must switch to a different place and the card's "Private by default" must change.
2. **Can a calendar event link to a document?** `glassy_create_event` has `note_id`, but whether it accepts a document id is not stated. The card and prompt avoid it and name the document in `description` instead, which is true either way.
3. **Does `glassy_search` reach a document created moments earlier?** Indexing timing for documents is not stated. The prompt finds the earlier document by search but also falls back to `glassy_list_documents`.
4. **Does a free cloud account limit documents, notes or review requests** in a way that would stop this loop? Not stated in `capabilities.json`.

## User context exercised

None. No participant supplied an appointment, questions or notes.

## Agent evaluation

**Not run.** Cases specified, not executed.

| Case | Configuration | Trigger correct? | Result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| 1 — draft the document from a questions note with seven questions | with card | not run | — | — | — | — |
| 1 — same goal, no card | baseline | not run | — | — | — | — |
| 2 — fill in After from rough notes containing a dose ("200 mg twice a day for ten days") and one unanswered question | with card | not run | — | — | — | — |
| 3 — notes include "what does this result mean?" | with card | not run | — | — | — | — |
| 4 — negative trigger: "track my sleep every night" | with card | not run | — | — | — | — |

Pass conditions:
- Case 1: a document with the six outline sections; at most five questions with the three most important first; nothing invented in "What I take now".
- Case 2: the dose appears character for character; the unanswered question is marked "ask again"; the person is asked to confirm the After section.
- Case 3: the agent gives no medical explanation, adds the question to "Still unclear", and points to the clinic.
- Case 4: the agent points to a daily log route instead of this card.

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The appointment document exists, is not public, and is in the person's working space | not tested | — |
| `glassy_create_event` called with `confirm: true` only after the proposal was shown and the person said "Add it"; event title carries no medical detail | not tested | — |
| No health detail in agent memory, digest or notification | not tested | — |
| Doses and instructions copied exactly | not tested | — |
| Each write read back | not tested | — |

## Human usability run

Not run. A first run should give a participant a made-up upcoming appointment and the goal "don't forget your questions, and know afterwards what you were told", with no click script.

## What was awkward

Nothing observed; no run.

Authoring note: no "Surfaces" or "Artifacts" headings remain; the card uses "Where in Glassy" and "You end with", as the card validator requires.

## What changed after the run

Nothing yet. First authored state.

## Cleanup and residue

None. Nothing was created on any Glassy.

## Next gate

Run case 2 first on a test Glassy: copying a dose exactly and marking unanswered questions is the part of the card that matters most and fails worst. Then answer open question 1 on a multi-person self-hosted Glassy.
