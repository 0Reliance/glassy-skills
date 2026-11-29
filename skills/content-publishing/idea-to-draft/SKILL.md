---
name: idea-to-draft
description: Turn a half-formed idea into a structured draft that keeps your own argument and carries a source trail — every claim pointing at material you opened. Use when you have an idea and scattered source material and want a draft that is still yours.
compatibility: Glassy cloud or self-host; no agent or AI required for the base loop. Meaning search needs a search model; when it is unavailable the card uses exact words and tags instead.
metadata:
  status: draft
  family: content-publishing
  works_with: cloud,self-host
  requires: none
  capabilities: notes,documents,search
  time_minutes: "45"
  risk: low
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# Idea to draft

**Promise** — "A draft that argues what I think, and shows where every fact in it came from."

**For** — You have a point you want to make and material scattered across notes, saved pages, voice memos and documents, and you want a structured piece that still sounds like you. If the draft already exists and the open question is what to do with it, use [draft-to-decision](../draft-to-decision/SKILL.md). If you only need to collect references for later, use [capture without sorting](../../personal-knowledge/capture-without-sorting/SKILL.md).

**Works with** — our cloud, your machine, or your own server. **No agent or AI is needed** for the base loop. Search by meaning needs a search model; where that is unavailable the card falls back to exact words and tags, and says so.

**Where in Glassy** — Notes · Documents · Glassy Keep · Voice Studio · Search · agent activity

## Choose your way

| If this is true now | Use this path |
|---|---|
| You want to do it yourself | Base loop below |
| Your material is in several places and you have under an hour | Gather route: pick the sources for this piece only, then draft |
| An agent may read and write | Agent route: it gathers, links and checks; you write the sentences that carry the argument |
| You have a deadline and too much material | Reduced route: one idea, three sources, one draft |
| Your voice has to survive the process | Voice route: you dictate or type the argument first; everything else is built around it |
| A stated access need changes the presentation | Same outcome; captions and transcripts instead of media, plain text instead of a board, a summary instead of the full trail |
| The material is already gathered | Start at step 4, not step 2 |

**Default:** the base loop. Ask only for missing information that changes which path is safe.

## Before you start

1. **One sentence of intent.** The point you want the piece to make. Without it you are writing a summary of your sources.
2. **Your material for this piece** — notes, saved pages, voice memos, documents. Choose it; do not bring your whole library.
3. **Who writes the sentences.** Default: you do. See *Customize* before you give that away.
4. **Where the draft lives.** A document, filed in your own folder so it stays in front of agent working papers.

## The loop

1. **Write the intent, one sentence, in your own words.** Before any searching. *Artifact: one sentence of intent.*
2. **Name the shape.** What this piece is — a note to a colleague, an article, a talk, a letter. One line. *Artifact: one line of shape.*
3. **Gather the sources for this piece only.** Search using the intent's key words. **Open what you find before you use it** — a search hit is a candidate, not a fact. Write the reason you are using each one. *Artifact: a source list with three to eight entries, each with a reason.*
4. **Point at where each source lives.** Link the note, the saved page, the voice memo, the document. *Artifact: a link per source.*
5. **Outline in your own words**, one line per section, before any prose. *Artifact: an outline.*
6. **Write the sentences that carry the argument.** The agent may reorder, tighten and check that every claim has a source. It does not get to decide what you are arguing. *Artifact: drafted sections in your voice.*
7. **Attach the source trail to the draft.** Every factual claim carries a source next to it, or a marker saying it is unverified and needs checking. *Artifact: a draft with an inline trail.*
8. **Open every cited source and confirm it says what you said it says.** A citation you did not open is a claim, not a source. *Artifact: a checked trail.*
9. **Name what is still missing.** The gaps belong in the draft, not in your head. *Artifact: one line of gaps.*

## You end with

One sentence of intent · one line of shape · a source list with a reason per entry · a link per source · an outline in your own words · one draft document with an inline source trail · a checked trail · a line naming what is still missing.

## Customize

- **Who writes the sentences** — default: you. An agent may gather, order, link and check; drafting prose is a separate decision you make deliberately.
- **How many sources** — default: three to eight. A piece with thirty sources is a research log.
- **How the trail is recorded** — default: inline, one source per claim. A Sources section at the end is fine when claims are whole paragraphs.
- **Length** — default: whatever the intent needs. A one-paragraph note and a two-thousand-word article are both legitimate.
- **Voice** — default: yours, including the words you would say out loud. If a machine's sentence survives, you chose to keep it.
- **Access and presentation** — default: text you can read aloud, one source per line. Ask for fewer sources, a shorter trail, a summary of long sources, or a voice-first pass; the outcome is the same draft with its trail.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

The draft opens cleanly, every factual claim points at a source you opened and confirmed, and a reader who knows you recognizes your reasoning rather than a summary of your sources.

## Variants

- **With an agent** — it gathers, links, and checks the trail; you write the argument sentences and do the final pass. The same outcome, one job each.
- **Voice-first** — dictate the intent and the argument paragraph first. The transcript becomes the outline and the draft grows around it.
- **No media** — a piece with no images, audio or video needs the same trail. The absence of media is not an exemption from sourcing.
- **Long piece** — one section at a time. Each section carries its own trail; the draft is assembled at the end.
- **Recurring pieces** — when the same kind of piece recurs, the reusable parts belong on a [reusable asset shelf](../reusable-asset-shelf/SKILL.md), and the trail still belongs to each draft.

## If it didn't work

- **What the user sees:** a draft that reads like a summary of the sources, with your point nowhere in it.
- **What to do:** the intent or the outline was written from the sources instead of from your point. Go back to step 1 and rewrite the intent, then step 5.
- **You cannot find a source you cited.** The trail was written from memory. Open the item; if it is not there, mark the claim unverified rather than deleting the trail.
- **The agent rewrote your sentences.** It was given license to draft prose. Keep the structure, restore your sentences, and tell it the rule.
- **Search returns nothing useful.** Check whether meaning search is degraded; search exact words and tags. A thin result is not proof that nothing exists.

## Do not

- Bring your whole library into one draft.
- Carry private source content into a draft without marking which part is private and who may see it.
- Cite a source you have not opened.
- Let a machine's sentences stand in for your argument without your own pass.
- Start with prose before the intent exists.
- Treat a clean, well-written draft as finished when its trail is still unverified.

## Agent prompt

If an agent gathers, links or checks any step of this card, use [prompt.md](prompt.md). It must keep the intent and the argument sentences yours, open every source before citing it, and report what it could not verify.

## Evidence

See [TESTED.md](TESTED.md). Source-reviewed against the current product documentation and a live instance's capability manifest; no run has been performed. This card stays a draft until one draft is produced with its trail opened and confirmed.
