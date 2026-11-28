# Universal helpers

Reusable procedures that several workflows share. Each one answers a single mechanical question — *what exactly do I do here?* — so that every card does not have to invent its own answer and drift from the others.

## A helper is not a skill

A workflow card is a promise to a person: a situation, a route, a loop, artifacts, and a testable completion condition. A helper is **not** that, and it is **not** publishable on its own.

| | Workflow card | Helper |
|---|---|---|
| Answers | "What will I be able to do?" | "How do I perform this step correctly?" |
| Triggered by | A person or agent naming the job | A card calling it from inside a step |
| Has a promise and a route | Yes | No |
| Has an outcome condition of its own | Yes | No |
| Published in the index | Yes, when its gates pass | No |
| Has evidence of its own | Yes (`TESTED.md`) | No — it inherits the card's evidence |

Consequences to keep in mind while writing or using one:

- **A helper has no independent status.** It is not `draft`, `agent-tested`, or `published`. It is only as current as the cards that call it.
- **A helper is never a trigger target.** It must not be described in a way that makes an agent select it directly; the card is selected, and the card names the helper.
- **A helper never promises an outcome.** "Check this" is a procedure. "You will have a clean workspace" is a card's promise.
- **A helper does not duplicate the card.** If a helper restates the card's route table, it will drift. Helpers cover the mechanics that cards share.
- **A helper cannot be published alone.** It has no completion condition a stranger could check, no route to choose, and no independent run.

What a helper *does* have: a **purpose**, a **when to use**, explicit **inputs**, a numbered **procedure**, a stated **output**, a **check** that a stranger could perform, and the **common mistake** that guard is there to prevent.

## How helpers compose into workflows

A card's step names the helper it uses. Example, from a card that creates a board:

> 2. **Choose the shape →** use [choose-note-document-board](choose-note-document-board.md): decide note, document, or canvas, and which lane it lives in.
> 3. **Create it →** write it with the safe-upsert rules in [safe-upsert-and-identity](safe-upsert-and-identity.md).
> 4. **Show it works →** confirm with [artifact-read-back](artifact-read-back.md) before you report it.

Three helpers, one card. Each helper is short enough to read in a minute and specific enough to be followed without interpretation.

Composition rules:

1. **One helper per mechanical decision.** If a step contains two questions ("what kind of thing?" and "where does it live?"), that is one helper with two inputs, not two helpers.
2. **Helpers never take the card's judgement.** The card decides *whether* to publish; the helper explains *how* to ask, confirm, and record.
3. **A card's route table decides whether a helper runs at all.** A no-agent card still runs the human-readable helpers (choose-current-context, artifact-read-back). An agent-assisted card runs all of them.
4. **The card keeps the artifact promise.** Helpers produce records; the card promises the artifact.
5. **Helpers do not chain into workflows on their own.** A helper never says "then go and do the next card."

## The fourteen helpers

| Slug | Settles | Called by (workflow slugs) |
|---|---|---|
| [capability-preflight](capability-preflight.md) | What this instance can actually do right now | give-your-agent-a-desk, know-the-limits-before-acting, one-agent-per-job, publish-without-a-surprise, give-an-agent-reach, work-here-answer-there, hand-off-with-a-receipt |
| [choose-current-context](choose-current-context.md) | Which route this person is on today | capture-without-sorting, plan-your-week, question-to-brief, daily-agent-brief, weekly-group-check-in, one-board-for-one-project |
| [choose-note-document-board](choose-note-document-board.md) | Note, document, or canvas board — and which lane | one-board-for-one-project, question-to-brief, idea-to-draft, reusable-asset-shelf, daily-agent-brief, morning-page-refreshes |
| [artifact-read-back](artifact-read-back.md) | Proof the artifact exists as written | capture-without-sorting, one-board-for-one-project, publish-without-a-surprise, review-before-publishing, hand-off-with-a-receipt, capture-to-lesson |
| [propose-confirm-act](propose-confirm-act.md) | Turning a consequential action into the person's decision | run-a-decision-queue, the-trust-ladder, publish-without-a-surprise, ask-the-group, meeting-to-movement, draft-to-decision |
| [decision-receipt](decision-receipt.md) | A durable record of decision, reason, and outcome | run-a-decision-queue, hand-off-with-a-receipt, draft-to-decision, the-trust-ladder, daily-agent-brief, publish-without-a-surprise |
| [memory-hygiene](memory-hygiene.md) | Keeping an agent's memory small, current, useful | remember-what-matters, house-rules-for-an-agent, one-agent-per-job, recall-that-comes-back, daily-agent-brief |
| [correction-and-retraction](correction-and-retraction.md) | Fixing a wrong record without leaving two truths | hand-off-with-a-receipt, remember-what-matters, run-a-decision-queue, publish-without-a-surprise, the-trust-ladder, review-my-draft |
| [evidence-pack](evidence-pack.md) | A pack another person can check without trusting you | review-before-publishing, capture-to-lesson, hand-off-with-a-receipt, reusable-asset-shelf, review-my-draft |
| [accessibility-review](accessibility-review.md) | The loop works for the access needs actually stated | shared-screen, course-from-your-notes, recall-that-comes-back, capture-to-lesson, ask-the-group, meeting-to-movement |
| [provenance-and-privacy](provenance-and-privacy.md) | Right lane, right audience, right permission, no secrets | publish-without-a-surprise, move-in-with-your-notes, give-an-agent-reach, two-homes-one-operating-picture, clear-the-desk, one-agent-per-job |
| [freshness-and-reverify](freshness-and-reverify.md) | Catching claims that no longer match the product | know-the-limits-before-acting, clear-the-desk, review-before-publishing, work-here-answer-there, morning-page-refreshes |
| [safe-upsert-and-identity](safe-upsert-and-identity.md) | Writing twice changes nothing; updating beats duplicating | capture-without-sorting, daily-agent-brief, morning-page-refreshes, hand-off-with-a-receipt, remember-what-matters, weekly-group-check-in |
| [cleanup-and-residue](cleanup-and-residue.md) | Leaving the workspace as you found it, minus the promise | clear-the-desk, capture-to-lesson, hand-off-with-a-receipt, invite-people-with-a-starting-setup, two-homes-one-operating-picture |

Workflow slugs in the table are the plain slugs of the cards in the approved capability map. They are referenced as plain text on purpose: a helper must not break when a card has not been authored yet. The index below marks each slug as **authored** (a card exists in this repository) or **planned** (named in the capability map, card not written yet).

## Workflow slug index

Slugs follow the capability map's candidate titles, lowercased and hyphenated. Where a card already exists, its own slug wins. A slug never names a product surface.

**A — Capture it, find it, keep it useful**

| Slug | Card | Outcome |
|---|---|---|
| `capture-without-sorting` | authored | One note, one page, one voice memo; three durable tags; find all three later. |
| `clear-the-desk` | authored | Archive finished work without losing searchability. |
| `move-in-with-your-notes` | authored | Start from an existing vault or library instead of an empty room. |
| `reading-pile-you-can-see` | authored | Capture first; review the reading and doing tags on a weekly pass. |
| `find-it-when-you-forgot-the-title` | authored | Meaning, words, tags, and links together; degraded search stated honestly. |
| `knowledge-gardening-with-the-graph` | authored | Find central material, orphans, and unexpected paths; turn them into a linked review. |
| `remember-what-matters` | authored | Teach an agent to retain preferences and constraints, not transcripts. |

**B — Give an agent a job without losing control**

| Slug | Card | Outcome |
|---|---|---|
| `give-your-agent-a-desk` | authored | Named identity, correct key and scope, its own working space, a first note found again. |
| `the-trust-ladder` | authored | Read, propose, ask before acting, act with receipts. |
| `run-a-decision-queue` | authored | Collect real choices, show consequences, answer in one sitting, record what happened. |
| `house-rules-for-an-agent` | authored | Three behavioural constraints that survive into a later session. |
| `daily-agent-brief` | authored | What changed, what finished, what needs you, and links to the artifacts. |
| `hand-off-with-a-receipt` | authored | Scope, expected result, evidence, correction path, and outcome in one unit. |
| `publish-without-a-surprise` | authored | The agent drafts privately; the person publishes or keeps it private; the outcome is visible. |
| `one-agent-per-job` | authored | A researcher, reviewer, and project agent with separate memory and scope. |

**C — Plan, research, and finish something**

| Slug | Card | Outcome |
|---|---|---|
| `plan-your-week` | authored | Fixed commitments, three outcomes, next actions, waiting-on, one thing dropped, a weekly close. |
| `one-board-for-one-project` | authored | Real notes, checklists, and decisions behind a linked project page, built and refreshed by an agent. |
| `question-to-brief` | authored | Search known material, capture missing sources, produce a cited comparison and an open-questions note. |
| `meeting-to-movement` | authored | Notes to decisions to owners to calendar to a next-meeting review. |
| `solo-founder-command` | authored | One person plus agents sees launch state, decisions, and next actions. |
| `review-my-draft` | authored | The agent critiques against a purpose, asks before rewriting, records the chosen changes. |
| `course-from-your-notes` | authored | Select linked source notes, arrange modules, create recall prompts and a course document. |
| `recall-that-comes-back` | authored | Deliberate reminders and review notes bring material back at the right time. |

**D — Let a household, club, or team work together**

| Slug | Card | Outcome |
|---|---|---|
| `invite-people-with-a-starting-setup` | authored | Each person joins with the intended look, groups, options, and an optional board copy. |
| `weekly-group-check-in` | authored | A recurring question gathers answers on one shared board. |
| `assign-it-and-let-today-carry-it` | authored | A checklist job gets a person, a due time, and a reminder; completion is visible. |
| `ask-the-group` | authored | A group question resolves by first answer, unanimity, majority, or one decider with advisers. |
| `shared-screen` | authored | One board ticked and added to on a common display without exposing the rest of the workspace. |
| `give-an-agent-reach` | authored | An agent can share, assign, and ask as itself; admin-only choices still go to a human admin. |
| `two-homes-one-operating-picture` | authored | Paired instances carry selected work while each keeps its own keys and limits. |

**E — Make, review, and publish**

| Slug | Card | Outcome |
|---|---|---|
| `idea-to-draft` | authored | Capture a half-formed thought, find related material, make a structured draft, keep the source trail. |
| `draft-to-decision` | authored | Link the draft to labelled choices; record what was approved and what changed. |
| `reusable-asset-shelf` | authored | Manifest-backed images, clips, and templates with provenance, checksums, and what each proves. |
| `capture-to-lesson` | authored | A real loop becomes steps, captions, a short video, and a matching skill card. |
| `review-before-publishing` | authored | Inspect the actual artifact, verify side effects, then request the publish decision. |

**F — Let the system work while you are away**

| Slug | Card | Outcome |
|---|---|---|
| `event-starts-an-agent` | authored | A calendar event dispatches a scoped job and leaves its session and result visible. |
| `morning-page-refreshes` | authored | An agent rebuilds a board from current notes, calendar, and decisions, and says what changed. |
| `work-here-answer-there` | authored | A cloud agent works; the owner answers its publish question at home; the originating instance executes it. |
| `know-the-limits-before-acting` | authored | The agent reads its instance, tools, budgets, publishing rule, and sync scope before choosing a plan. |

## Using a helper

**An agent** reads the card first, then opens only the helpers that card's route needs. A helper that the card does not name is not part of the run.

**A person** can read a helper directly when they are doing the step by hand. The inputs and the output are written for either reader; nothing in a helper assumes an agent is present.

Either way, the helper's *check* is the part that matters: it is the line that says the step is done in a way somebody else could confirm.

## Rules for writing a helper

1. **Purpose first, in one sentence.** If the purpose needs two sentences, it is two helpers.
2. **Inputs are things the caller already has.** Do not invent a context questionnaire.
3. **Procedure steps are numbered and each one changes state or produces a check.** "Consider whether…" is not a step.
4. **The output is a named thing**, not "the agent will know it worked".
5. **The check is observable.** Someone else can run it and get the same answer.
6. **The common mistake is the specific failure this helper exists to prevent** — not a generic warning.
7. **Link by plain slug.** Reference workflow slugs as text. Do not link to card directories that may not exist yet.
8. **Speak in capabilities, not in versions or screens.** "Read the capability manifest" survives a release; a menu position does not.
9. **No secrets, no environment specifics, no product versions, no hype.** The same rules the cards obey.
10. **If a helper needs a decision the card owns, stop at the boundary** and say which card owns it.

## Checking this directory

```bash
python3 scripts/validate_helpers.py
```

It checks that every helper has the required sections, that each file's slug matches its name, that the README lists every helper, and that every workflow slug a helper references is one this repository knows about. It checks structure only — the same limit as the card validator.
