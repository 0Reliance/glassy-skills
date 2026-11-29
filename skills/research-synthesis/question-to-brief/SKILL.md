---
name: question-to-brief
description: Turn a real question and existing material into a sourced brief with open questions. Use when you need an answer trail, not forty tabs.
compatibility: Glassy capabilities and prerequisites are stated in this card; check the running instance before acting.
metadata:
  status: draft
  family: research-synthesis
  works_with: cloud,self-host
  requires: agent-optional
  capabilities: search,notes,documents,capture
  time_minutes: "20"
  risk: low
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---
# Question to brief

## Promise
I have a brief I can defend, and I can see what it does not answer.

## For
A researcher, student, builder, or curious person with a concrete question and some starting material. If you only need to locate one known item, use the search workflow.

## Works with
Cloud or self-host, with or without an agent. AI can help synthesize, but the human checks sources and citations.

## Where in Glassy
Search · Notes · Documents · Capture

## Choose your way
| Situation | Route |
|---|---|
| No agent/AI | Gather and annotate sources manually, then write the brief |
| Agent may search/read | Agent gathers and drafts; you verify every load-bearing claim |
| Meaning search is degraded | Use words, tags, titles, and known links; record the limitation |
| Sources disagree | Show the disagreement rather than averaging it away |

**Default:** use the shortest safe route that produces the promised artifact. Ask only for missing context that changes feasibility, safety, or route; do not infer user types.

## Before you start
1. One answerable question and its intended use.
2. At least two real sources or an honest plan to capture them.
3. A citation form you can check: title plus link or item reference.

## The loop
1. **Frame → write the question, audience, and decision it informs.** Add what would count as enough evidence.
2. **Search → find known material and read the actual items.** Record degraded retrieval if present.
3. **Capture → add only missing sources that matter.** Write why each source is relevant.
4. **Draft → create a document with answer, evidence, disagreement, and open questions.** Attach a citation to every load-bearing claim.
5. **Verify → reopen each citation and compare what it supports.** Remove unsupported claims.
6. **Close → name the next research or decision step.**

## You end with
Sourced brief · source list with links/references · open-questions section · retrieval limitations and next step.

## Customize
- Choose brief length, citation style, and audience.
- Use two sources for a narrow question; add breadth only where disagreement requires it.
- Keep a separate speculation label for ideas.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when
Every important claim has a readable source, disagreements are visible, and you can explain the answer and its limits.

## Variants
- **Quick brief:** answer, two sources, one open question.
- **Agent-assisted:** agent drafts and supplies trace; human verifies citations.
- **Accessibility:** offer a short summary and structured text before any audio/video version.

## If it didn't work
- **Search finds nothing by meaning:** check degraded status and try exact words/tags; do not conclude nothing exists.
- **A citation does not support the sentence:** remove or rewrite the sentence.
- **The brief becomes a source dump:** restore the question and decision first.

## Do not
- Do not invent citations or fill gaps with confident prose.
- Do not hide disagreement.
- Do not publish the brief or send it externally without a separate yes.

## Agent prompt
When an agent participates, use [prompt.md](prompt.md). It must preserve the owner's choices, verify artifacts, respect approval boundaries, and clean up test items.

## Evidence
See [TESTED.md](TESTED.md). This is a source-reviewed draft, not a demonstrated outcome.
