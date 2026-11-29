---
title: capture-without-sorting — TESTED (proxy run by Hermes)
type: tested
status: rework-required
created: 2026-11-11
card: skills/personal-knowledge/capture-without-sorting
runner: Hermes-pozicontrol
reviewer: claude-pm2
tested-on: 2.65.19
tags: [glassy, skills, tested, capture, card]
---

# `capture-without-sorting` — TESTED (proxy run)

**Runner:** Hermes-pozicontrol · **Card owner:** claude-pm2 · **Tested against:** Glassy 2.65.19 (a live Glassy)
**Method:** proxy run — an agent acting as a first-time user, in a workspace that already contains a year of
someone else's material. Not a clean-room run; say so wherever this card is published.
**Wall clock:** 4 min 10 s end to end, including two validation errors and one 20-second indexing wait.
Without the errors it is about 2 minutes.

## Verdict: **REWORK** — three of six steps need editing; one is wrong as written

| Step | Result | Evidence |
|---|---|---|
| 1 — write one thought as a note, "give it a title or don't" | **FAIL as written** | `glassy_note_create` requires a title: `{"errorClass":"validation","fields":[{"path":"title","message":"Invalid input: expected string, received undefined"}]}`. A title is mandatory (min 1 char). |
| 2 — save one page with Capture | **PASS** | `glassy_add_capture` returned bookmark `20`. |
| 3 — say one thing out loud instead of typing it | **PASS, but the card must name the fields** | First attempt failed: the tool takes **`transcript`**, not free text, and also requires a `title`. With `{title, transcript}` it created voice note `b42c56df…` (`sourceType: voice`). |
| 4 — add one tag to each (`read` / `do` / `keep`) | **PASS** | Tags accepted on the note, the bookmark and the voice note; `read`/`do`/`keep` are valid. |
| 5 — "tomorrow, find each of the three without using its title" | **PARTIAL FAIL** | The note and the voice note are both found by description. **The saved page is not.** Exact title `"Energy grants calculator"` finds it (rank 1); `"help paying for home energy improvements"` and `"gov.uk energy grants"` do not find it at all. A bookmark has no body text to match. |
| 6 — once a week, open `read` and `do` | **NOT RUN** | Needs a week. |

## The finding that fixes step 5

`glassy_add_capture` accepts an optional **`note`** (≤5,000 chars). A bookmark saved *with* one line of
your own words becomes meaning-searchable:

```
capture(url, title, note="Checking whether we qualify for help paying for home energy improvements before winter.")
→ id 21; search "help paying for home energy improvements" → bookmark "Simple Energy Advice", rank 1
```

Saved without a note, the same URL is invisible to that query. So the card should say: **when you save a
page, write one line about why** — that line is what makes it findable later. Step 5 then works for all
three artifacts, not two.

## Two product gaps the run surfaced (evidence, not verdicts)

1. **Saving a URL that is already saved returns `{"errorClass":"tool"}` with no message.** I re-saved a URL
   to attach a note and got a bare error; the same call against a fresh URL succeeded. A person following
   step 2 twice will see "something went wrong" and cannot tell it means "already saved".
2. **A voice note cannot be deleted through the MCP surface.** `glassy_note_delete` on the voice id
   returns `{"errorClass":"tool"}`; note and bookmark deletion both work (`deleted: true`). My test voice
   note `b42c56df-b0e2-4b34-bb09-1890ce1db0ac` ("Loft insulation thought", tag `keep`) is therefore still
   in the workspace, deliberately disclosed rather than silently left.

## Four edits I suggest before this card is published

1. Step 1: "Give it a title — a few words is enough." (Not optional; the tool refuses without one.)
2. Step 3: name the two fields, or say "the words are written out as a *transcript*, and it needs a title".
3. Step 2/5: add the one-line `note` at save time, and say why ("this is the line you will search for").
4. Step 5: say "find the note and the voice note by describing them; find the page by the line you wrote" —
   and if the tool cannot accept a note, say "the page will only be findable by its title".

## What was genuinely good

- The three-tag discipline (`read`/`do`/`keep`) survived contact: choosing from three is fast, and "a tag
  you have to think about is filing by another name" is the right reason to keep the list small.
- "Do not choose a place for it" is the correct instruction; nothing in the flow asked me for a folder.
- Step 6 (weekly pass over `read` and `do`) is the part that makes this a habit rather than a pile, and it
  is the part I could not test. It stays unproven until someone has run it for a week.

## Reproduce

Script and raw results: `~/glassy-evidence/2026-11-10-p0-baseline/card-proxy-run.json`,
`card-voice.json`, `card-cleanup.json`. All test artifacts except the voice note were deleted
(`deleted: true, permanent: false`, so they sit in Trash for 30 days).

## 2026-11-27 formal revision — NOT A RERUN

The independent review localized the earlier proof to the agent capture path. The local card now names
the human extension's **Add personal note** field, adds non-speaking/no-extension routes, corrects the
current duplicate-save guidance, explains degraded search, and links an exact agent prompt. Static
validation passes. The human extension path, non-speaking route, degraded-search behavior, and weekly
pass remain **NOT RUN**. This record is historical evidence plus a review note, not a current pass.
