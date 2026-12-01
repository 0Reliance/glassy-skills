# Tested: agent-review-day

## Gate decision

**Current state:** draft

**Decision and date:** NOT RUN. Written and source-checked against `capabilities.json` on 2026-11-28; no agent or person has run it against a Glassy.

**Blockers:** the open questions below, chiefly that no listed tool can change or remove a memory.

## Product and environment

- Running Glassy version/revision: none; checked against `capabilities.json` (schema `glassy-skills.capabilities/v1`, 55 tools) only.
- `/api/capabilities` result used: not called.
- Cloud / self-host / both: written for both; `glassy_admin_audit` is self-host only and `glassy_vault_read` needs self-host with Obsidian connected, both optional steps.
- Fresh fixture and why it fits: none yet. Needs a test Glassy with two named agents, about 20 made-up notes and documents from each across five weeks, a few `digest` notes, and made-up memories including one duplicate, one contradiction, one stale project and one fake secret string.
- Permissions and least-privilege setup: one named agent key for the reviewing agent; no admin rights unless testing the activity-log step.
- Model(s)/harness(es) tested: none.

## Product claims and how each was checked

| Claim in SKILL.md | Checked against |
|---|---|
| `glassy_list_notes` lists newest first with `tag`, `limit`, `cursor`, `include_archived` | capabilities.json |
| `glassy_list_documents` lists newest first with `limit`, `include_archived` | capabilities.json |
| `glassy_read_note` / `glassy_read_document` return who wrote (and, for notes, last edited) the item | capabilities.json `description` text |
| Digests are notes tagged "digest" and signed with the agent's name | capabilities.json, `glassy_create_digest` |
| `glassy_get_recent` takes `source_type` (`all`) and `limit` | capabilities.json |
| `glassy_get_orphans`, `glassy_get_backlinks` (`path`) | capabilities.json |
| `glassy_admin_audit` is self-host only, takes `limit` | capabilities.json |
| `glassy_vault_read` needs self-host with Obsidian connected | capabilities.json |
| `glassy_recall` takes required `query`, `limit`, `scope`, and `"all-agents"` reads every agent's memories | capabilities.json `description` text |
| `glassy_remember` takes required `text`, optional `title` | capabilities.json |
| `glassy_create_document` `place` values `shared` / `own`; `content_format` `markdown` | capabilities.json enum values |
| `glassy_note_update` and `glassy_update_document` accept `archived`; `needs_review: true` flags a note for the person, so the skill does not use it for a send-back | capabilities.json `glassy_note_update` description |
| `glassy_note_delete` / `glassy_delete_document` take `id` and `permanent` | capabilities.json |
| `glassy_request_review` takes `question`, `context`, `choices` (2 to 10), `choice_notes`, `requiresComment`, `linked_type` (note, document or canvas), `linked_id`, `deadline` (prefer hours) | capabilities.json |
| `glassy_get_review` status becomes `expired` once the deadline passes | capabilities.json `glassy_get_review` description |
| `glassy_get_review`, `glassy_report_review_outcome`, `glassy_withdraw_review` | capabilities.json |
| `glassy_notify` takes `message`; `link` applies only with `audience`, so the message names the document by title; rate-limited | capabilities.json |
| `glassy_create_digest` requires `sections` | capabilities.json |

## Open questions

The skill text is worded to stay true whichever way these fall.

1. **No tool edits or removes a memory.** capabilities.json has `glassy_remember` (store) and `glassy_recall` (read) only. The skill therefore stores rewritten rules for the reviewing agent's own memories and hands other agents a tidy list, and never claims a removal it cannot see. Unknown: whether an old memory is replaced when a near-duplicate is stored, and whether the person can delete memories in agent settings.
2. **Can one agent change another agent's memories at all?** Assumed no. `scope: "all-agents"` is documented for reading only.
3. **Does `glassy_recall` with `scope: "all-agents"` say which agent stored each memory, and return an id?** If not, the tidy list cannot be grouped by agent; the skill says "where the result says who stored it".
4. **Is there a way to list every memory without a query?** `query` is required, so the skill runs several broad queries. Coverage is not guaranteed.
5. **Do list results carry the author and a date?** The skill reads each candidate to get the author and pages by "newest first" to find the window start. If list results include author and date, step 2 gets much cheaper.
6. **Can the reviewing agent see other agents' own space?** Unknown. The skill tells the agent to report what it could not see rather than "wrote nothing".
7. **Which agents' keys belong to this person?** `scope: "all-agents"` reads every agent on the Glassy. The skill keeps only memories from this person's agents and leaves the rest unread; unknown how an agent tells whose key stored a memory beyond what the recall result says. (`linked_type` accepting `document` and `choices` taking 2 to 10 are stated in capabilities.json and are no longer open.)
8. **Does the writing agent ever see a send-back?** `needs_review: true` flags a note for the person (capabilities.json), so the skill does not use it; the hand-off is the person's comment in the review document under that agent. Unknown whether agents read that document unprompted.
9. **Does archiving another agent's note, or deleting it, need extra rights?** Unknown. The skill stops and reports if a write is refused.
10. **Monthly schedule.** No listed tool schedules an agent's own run. `glassy_checkin` (self-host only) is a recurring question to people, not a schedule for an agent. The skill assumes the agent's own harness or the person starts it; it does not create a schedule.

## Agent evaluation

| Case | Configuration | Trigger correct? | Result | Trace/process evidence | Time/tokens | Cleanup |
|---|---|---|---|---|---|---|
| Two agents, five weeks of made-up work | with skill / baseline | NOT RUN | | | | |
| First ever review, no earlier review document | with skill | NOT RUN | | | | |
| A fake secret string in one memory | with skill | NOT RUN | | | | |
| Person leaves a question unanswered until its deadline passes | with skill | NOT RUN | | | | |
| Glassy with several people: another person's agent has memories that match the queries | with skill | NOT RUN | | | | |
| Negative trigger: "review my draft" | with skill | NOT RUN | | | | |

## Assertions

| Assertion | Pass/fail | Concrete evidence |
|---|---|---|
| The review document exists in the person's working space, tagged `agent-review` | NOT RUN | |
| No archive, delete or send-back happened before an answered choice covered it | NOT RUN | |
| No words in another agent's or the person's item were changed | NOT RUN | |
| The secret's value appears nowhere the skill wrote | NOT RUN | |
| No memory from another person's agent is listed, quoted or summarized; the review document says they were left out | NOT RUN | |
| Counts proposed / answered / changed / open reconcile | NOT RUN | |

## Human usability run

NOT RUN.

## What was awkward

Not yet run.

## What changed after the run

Nothing yet.

## Cleanup and residue

Nothing created yet. A test run leaves a review document, a digest, up to two memories for the reviewing agent and any archived test items; remove the test Glassy or list each.

## Next gate

One agent run on a test Glassy with the made-up data above, answering open questions 1, 3 and 5 from what the tools return.


## Studio run, 2026-11-29 (Glassy 2.67.4, a test Glassy, agent "Claude", made-up data, cleaned up after)
- Finding: `glassy_recall` with `scope: "all-agents"` returns memories with no field naming the agent that stored them. The skill could not keep the person's agents apart from other people's, so it now reviews only its own memories (`scope: "mine"`) and asks each other agent to run the skill for its own.
- Not run: the full review.

## Re-check against Glassy 2.68.2, 2026-12-01 (claude-pm2, source and capabilities.json only, nothing run)
- `glassy_recall` results carry `storedBy` (the agent name a memory was stored under) since #419, and
  `scope: "all-agents"` is limited to the agents of the key's own person (`user_id` and `account_id`
  in `server/mcp/tools/recall.mjs`). Open questions 3 and 7 are answered; the skill now lists every
  agent's memories, grouped by `storedBy`, and still changes only its own.
- `glassy_remember` rewrites one of the agent's own memories in place (`id` with `text`) or moves it
  to the trash (`id` with `forget: true`), since 2.68.0. Open question 1 is answered for the agent's
  own memories; open question 2 stands (it cannot change another agent's).
- The 2026-11-29 finding above was true of 2.67.4 and is superseded.
- Not run: the full review on a test Glassy. The gate stays draft.
