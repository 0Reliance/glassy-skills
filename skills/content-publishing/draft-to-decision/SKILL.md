---
name: draft-to-decision
description: Review a draft against a stated purpose and turn it into a decision you made — publish, revise, hold, or drop — with the changes you accepted written down. Use when a draft exists and the open question is what happens to it.
compatibility: Glassy cloud or self-host; no agent or AI required for the base loop. An agent may gather critique and raise the decision; the choice stays yours.
metadata:
  status: draft
  family: content-publishing
  works_with: cloud,self-host
  requires: none
  capabilities: notes,documents,decisions,search
  time_minutes: "30"
  risk: low
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# Draft to decision

**Promise** — "My draft ends with a decision I made, the changes I accepted written down, and the trail still open behind it."

**For** — A draft exists and the open question is what happens to it. If the draft does not exist yet, use [idea to draft](../idea-to-draft/SKILL.md). If the question is what may go public and who may publish it, use [publish without a surprise](../../working-with-agents/publish-without-a-surprise/SKILL.md). If the piece is finished and the only remaining question is whether it is safe to send out, use [review before publishing](../review-before-publishing/SKILL.md).

**Works with** — our cloud, your machine, or your own server. **No agent or AI is needed** for the base loop; a reviewer can be a person, an agent, or both. Where an agent raises the decision, the choices and their consequences are shown to you before you answer.

**Where in Glassy** — Notes · Documents · Decisions · Search · agent activity

## Choose your way

| If this is true now | Use this path |
|---|---|
| You want to review it yourself | Base loop below |
| A reviewer may read your draft | Agent route: it critiques against your stated purpose and raises the decision; you choose |
| The draft has a source trail | Keep the trail; check it during review, not after publishing |
| Several people weigh in | Group route, on a self-hosted instance where the group can actually decide |
| You are short on time | Reduced route: purpose, three checks, one decision |
| A stated access need changes the presentation | Same outcome; read the critique aloud or as a summary, request a short critique instead of a long one |
| The piece is already out and you regret it | Not this card. Unpublish first, then decide what to do next |

**Default:** the base loop. Ask only for missing information that changes which path is safe.

## Before you start

1. **The stated purpose.** One sentence saying what this piece is for and who it is for. A review without a purpose is taste, and it will not tell you anything.
2. **The draft itself**, and its source trail if it has one.
3. **The decision you are making.** Publish, revise, hold, or drop. Four real options; the ones that apply to you.

## The loop

1. **Write the purpose in one sentence.** *Artifact: one sentence of purpose.*
2. **Read the draft once against that purpose.** What it does, what it skips, where it argues something else. *Artifact: three or fewer observations.*
3. **Check the trail while the draft is open.** Every claim that states a fact has a source you opened, and that source says what the draft says it says. A claim with no source, or a source that no longer says it, is a finding — not a footnote. *Artifact: checked claims, or a list of unverified ones.*
4. **Separate what is wrong from what is different.** A factual error, an unsupported claim, and a sentence you would have written differently are three different findings. Only the first two are defects. *Artifact: findings sorted into error, unsupported, and preference.*
5. **Choose the decision.** Publish, revise, hold, or drop — with one line of consequence for each so the choice is legible later. *Artifact: one decision with its consequence.*
6. **Write down the changes you accepted.** Which findings you took, which you did not, and why. This is the record that stops the same argument happening again. *Artifact: an accepted-changes list.*
7. **Raise the decision where it can be answered.** With an agent, a question in Decisions with two to ten real choices and one consequence line each. Without one, the decision and the accepted changes live in the draft itself. *Artifact: one question, or one recorded decision.*
8. **Record the outcome.** What was actually done because of the decision, next to the decision. A decision without an outcome comes back. *Artifact: one recorded outcome.*
9. **Read the artifact back.** Open the draft. Confirm it still says what you approved and that the trail is still attached. *Artifact: one read-back.*

## You end with

One sentence of purpose · three or fewer observations · checked claims · findings sorted into error, unsupported and preference · one decision with a consequence line · an accepted-changes list · one question or one recorded decision · one recorded outcome · one read-back.

## Customize

- **The decision set** — default: publish, revise, hold, drop. Remove the ones that cannot apply; a decision with one live option is not a decision.
- **How findings are sorted** — default: error, unsupported, preference. Only the first two need fixing before release.
- **Who reviews** — default: you, then an agent or a person for a second pass. Two readers is usually enough.
- **Length of critique** — default: short and specific. A long critique you do not read is a draft nobody reviewed.
- **Where the record lives** — default: in the draft, at the end, so it travels with the piece.
- **Access and presentation** — default: text you can skim, with the purpose restated at the top. Ask for fewer findings, a shorter critique, a read-aloud version, or a summary of each source; the decision and the record are unchanged.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

The draft carries a decision you made, the changes you accepted written down, and its outcome recorded — and every factual claim still points at a source you opened.

## Variants

- **With an agent** — it critiques against your stated purpose and raises the decision with real choices. It does not choose, and it does not rewrite the draft without you.
- **Group review** — on a self-hosted instance with people, ask the group with a rule for when it counts as decided: first answer, everyone, most, or one named person. Only if that group can actually decide.
- **A long piece** — review one section at a time against the same purpose. A decision per section is a decision per section.
- **A piece with no trail yet** — review it anyway, but treat every factual claim as unverified and say so in the record.
- **Revising after the decision** — revise, keep the accepted-changes list, and re-open the decision rather than starting a new one. The record of what you accepted is what makes the revision checkable.

## If it didn't work

- **What the user sees:** the review is a list of taste, and you cannot tell what to do about any of it.
- **What to do:** the purpose was missing or too broad. Write it in one sentence and re-read against it; most taste disappears when the purpose is specific.
- **The agent rewrote the draft instead of critiquing it.** That is the wrong job and it destroys the record of what you accepted. Restore your text, keep the critique, and change what you asked for.
- **A decision keeps coming back.** Its outcome was never recorded, so the system cannot tell it was settled. Record the outcome next to the decision.
- **A source no longer says what the draft claims.** The piece was built on a source that moved. Fix or cut the claim before anything else.

## Do not

- Rewrite the draft while reviewing it. Critique first, then decide, then change.
- Let a reviewer's phrasing replace your own sentences without your agreement.
- Accept a finding as a defect without sorting it into error, unsupported or preference.
- Let a reviewer make the decision, or pick the choice for you.
- Publish on prose quality alone. A polished draft with an unchecked trail is not ready.
- Drop the accepted-changes list. It is the only record of why the piece reads the way it does.

## Agent prompt

If an agent critiques, rewrites, or raises the decision for this card, use [prompt.md](prompt.md). It must critique against the stated purpose, keep the draft's wording under my control, offer real choices with consequences, and record the outcome so the decision does not return.

## Evidence

See [TESTED.md](TESTED.md). Source-reviewed against the current product documentation and a live instance's capability manifest; no run has been performed. This card stays a draft until one draft is reviewed against a stated purpose and ends in a recorded decision.
