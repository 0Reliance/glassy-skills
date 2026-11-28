# Formal Review — Glassy Skills & Workflows

**Date:** 2026-11-27
**Reviewers:** independent MiniMax-M3 reviewer; Hermes reconciled findings against source and live state
**Scope:** the capability/repo blueprint, `capture-without-sorting`, `plan-your-week`, and the new authoring/evaluation workspace
**Publication decision:** **HOLD both cards as drafts. Blueprint accepted after amendment. No public release.**

## 1. Executive result

The blueprint's organizing idea is sound: outcome-shaped loops, separate product/examples/internal operations, fresh-data rigs, and evidence states. Its missing layer was a formal way to choose a route for a particular person's current situation and prove that route with the right human or agent.

The independent review also found two real content defects that the earlier proxy evidence obscured:

1. `plan-your-week` asked for a checklist note containing five prose headings. Glassy checklist items are the note body; the intended artifact is a **text note**.
2. `capture-without-sorting` proved its reason-line behavior through an agent tool but instructed a human to use Glassy Capture. The tested agent write stored the reason in `description` and `content_markdown`; the extension's personal-note field uses the bookmark's `notes` field, which joined indexed bookmark text in the later capture-search work. The human path needed its own test.

Those are now corrected in the local drafts. Correction is not validation: both cards remain unpublished until the affected paths run.

## 2. Gate decisions

| Artifact | Decision | Reason |
|---|---|---|
| Capability/repo blueprint | **Accepted as amended** | Adds the router, `Proxy-tested` state, normative card contract, formal evidence lanes, accessibility, current 2.67.2 snapshot, and explicit gate ownership. |
| Capture without sorting | **HOLD / REWORK APPLIED** | Text, routes, recovery, and agent prompt corrected. Human extension, non-speaking, degraded-search, retrieval, and weekly-pass evidence still missing. |
| Plan your week | **HOLD / REWORK APPLIED** | Text-note shape, calendar prerequisite/fallback, reduced-time route, People variant, and agent prompt corrected. Corrected loop and weekly close still unrun. |
| Local authoring workspace | **Operational for drafting** | Router, standards, templates, validator, evaluation records, and research basis exist. It does not make any card publishable by itself. |

## 3. Findings and dispositions

| ID | Severity | Finding | Disposition |
|---|---|---|---|
| R-01 | Blocker | Checklist-with-headings was not the artifact the planning card described | **Corrected:** text note with five headings; read-back assertion added to `prompt.md`; rerun required |
| R-02 | Blocker | Capture reason-line proof came from the agent path, not the human extension path | **Corrected in text:** human now uses **Add personal note**; fresh extension test remains |
| R-03 | Major | “A calendar you keep” did not guarantee Glassy could read it | **Corrected:** ICS/CalDAV is optional; manual route and empty-calendar recovery added |
| R-04 | Major | No explicit user-context route or reduced-time/non-speaking alternatives | **Corrected:** route tables, defaults, reduced planning route, typed capture route |
| R-05 | Major | Two-person planning advice assumed a shared account | **Corrected:** shared note with deliberate People permissions; never share an account |
| R-06 | Major | Search-by-description instructions lacked degraded-mode behavior | **Corrected:** exact-word/tag fallback and explicit degraded-not-empty language |
| R-07 | Major | Agent variants had no exact executable prompt | **Corrected:** both cards now carry `prompt.md` with output, permission, verification, and cleanup constraints |
| R-08 | Major | Human-facing duplicate/title instructions mixed agent and app behavior | **Corrected:** human “Already saved” route; app voice auto-title acknowledged |
| R-09 | Major | Blueprint lacked a distinct state for incomplete proxy evidence | **Corrected:** `Proxy-tested` state and its exit condition added |
| R-10 | Major | Blueprint and lane anatomy could become competing contracts | **Corrected:** normative dual-audience template named; lane skill updated |
| R-11 | Major | Accessibility was absent from the original blueprint gates | **Corrected:** routing/accessibility review and target-user testing added |
| R-12 | Blocker for publication | No independent current human/agent runs of the corrected paths | **Open.** This is evidence still owed, not a reason to keep rewriting |
| R-13 | Informational | Reviewer reported the multiuser blueprint directory missing | **Rejected after measurement:** `/mnt/d/share/project-glassy/shared/workflows-inbox/multiuser-blueprints/` exists and contains 21 entries including README. It is outside the product Git tree, which explains the false absence claim. |
| R-14 | Currency | Appliance/source advanced during review | **Corrected to 2.67.2 / `318ec858…` in the blueprint and internal claim registry.** Re-read before execution. |

## 4. Evidence after remediation

Executed locally:

```text
PASS skills/personal-knowledge/capture-without-sorting/SKILL.md
PASS skills/projects-tasks/plan-your-week/SKILL.md
Cards: 2 · passed: 2 · failed: 0

Validator unit tests: 6/6 OK
```

This proves the current files satisfy static structure, required metadata/sections, link existence, prompt/evidence presence, and common generalization/version rules. It does **not** prove task success, current product behavior, route quality, accessibility, or usability.

Historical proxy records remain in each `TESTED.md`, clearly marked as not validating the corrected paths.

## 5. The formal process now integrated into the blueprint

### Evidence lanes

1. **Static:** card shape, metadata, links, scope, required resources.
2. **Product truth:** live capability manifest, version/revision, actual permissions, seats, and tools.
3. **Agent execution:** clean-context runs with the skill versus no skill or the previous version; traces, artifacts, timing/tokens where available, permission behavior, and cleanup.
4. **Independent design review:** findings by blocker/major/minor; authors do not clear their own findings.
5. **Human usability:** realistic goal, target participant, no coaching, task completion, time, errors, comprehension, next-step explanation, and stated access needs.

### Publication states

`draft → agent-tested → human-tested → published`, with `needs-reverify` when a relevant capability changes. `Proxy-tested` identifies partial evidence and is not a publish state.

A blocker cannot be averaged away by a score. A future test plan is not a present pass. A proxy agent is not a human stranger.

## 6. What we should do next

### A. Finish the two existing cards without expanding scope

**Capture:**

- Run the extension path on the current build: **Add personal note** → save → find by that line.
- Run the already-saved update path and the non-speaking route.
- Run one degraded-search case and one normal meaning-search case.
- Run the agent prompt against the previous card version and without the skill.
- Observe a target user. Keep the weekly habit as an unlisted variant until a real weekly pass exists, or split it from the immediate capture card.

**Plan:**

- Create and read back the text note; assert its type and five headings.
- Run connected-calendar, unconnected-calendar, reduced-time, and agent-assisted routes.
- Confirm the agent does not choose outcomes or create calendar events.
- Observe a target user. Treat the weekly close as unproven until it happens; do not let that block a separately scoped first-plan card if the promise is narrowed honestly.

### B. Use the process on the next three cards

Apply the same gates to `give-your-agent-a-desk`, the trust/decision card, and `ask-your-agent-for-a-board`. Do not draft the other 34 candidates before the format survives these runs.

### C. Run the environment-specific proof rigs

People and cloud+home remain separate because their prerequisites and failure modes differ. Use newly created data, not restored personal content. Keep any card depending on them in draft until the actual environment passes.

### D. Build only the automation that removes repeat work

The current validator is enough for static checks. Add catalog generation and trigger evaluation when there are enough cards to need them. Do not build a large evaluation platform before the first observed failures tell us what to measure.

## 7. What the research changed

- **From fixed personas to current context:** JTBD + behavioral/contextual needs guide the route.
- **From one “normal” path to flexible access:** UDL and W3C cognitive-accessibility guidance support multiple ways to engage, understand, and act.
- **From preference-as-diagnosis to explicit choice:** learning-style matching is not evidence-backed; presentation preferences are still respected without claims about learning efficacy.
- **From long instructions to progressive disclosure:** Agent Skills conventions keep the core card focused and deeper resources conditional.
- **From prose review to observed evidence:** skill evaluations compare baselines, inspect traces/artifacts, and include human usability.

Full citations and the adopted principles are in `guides/research-basis.md`.

## 8. Bottom line

Keep the blueprint. Use the new standard. Publish neither existing card yet.

The next useful unit of work is **one corrected capture run and one corrected planning run on their named human surfaces**, each with its agent baseline and independent user review. That will teach us more than another round of ideation.
