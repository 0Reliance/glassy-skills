---
name: work-here-answer-there
description: Answer an agent's publish question on either your home or hosted Glassy and have the originating instance carry out your choice. Use when Cloud Sync links the two and the agent has prepared something private to publish.
compatibility: Requires paired home and hosted Glassy instances with Cloud Sync, a named agent, and a private note or document with a publish question. Current capability and sync support must be checked before use.
metadata:
  status: draft
  family: working-with-agents
  works_with: cloud,self-host
  requires: agent,cloud-sync
  capabilities: notes,documents,decisions,cloud-sync,search
  time_minutes: "20"
  risk: high
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# Work here, answer there

## Promise

I can answer an agent's publish question on either Glassy, and the Glassy that asked carries out my choice.

## For

Someone who uses Glassy at home and on the hosted cloud. An agent has created a private note or document and asked whether to publish it. You want to answer from whichever instance you have open without losing or misapplying the decision.

If there is only one Glassy, answer at that origin directly. If you only need to save an answer without publishing it, use a note-writing workflow instead.

## Works with

A paired home-and-cloud setup with Cloud Sync and supported review synchronization. The agent works on the **origin** instance. Notes, documents, agent memories, questions, and answers can travel; keys, notices, public state, and plan limits remain instance-specific.

## Where in Glassy

Notes · Documents · Decisions · Cloud Sync · Agent status · Public/publish state

## Choose your way

| Situation | Route |
|---|---|
| You are on the origin now | Answer there; the origin acts directly |
| The question synced to the other Glassy | Review the linked item and answer there; the origin acts when the answer arrives |
| The origin is busy or unavailable | The question remains waiting and the answer is carried out on a later sync |
| You answered differently on both | The later answer wins; deterministic tie handling applies |
| You only want a safe test | Choose **Keep private** and verify that choice, rather than publishing a probe |

**Default:** Keep private until you have reviewed the exact artifact, destination, and consequences. Never infer permission from the agent's confidence.

## Before you start

1. Confirm both instances are paired and the relevant notes/documents/reviews sync lanes are enabled.
2. Let the agent read its instance status: cloud or self-host, available tools, limits, publish rule, and sync context.
3. Identify the origin and the exact private note/document. Read the actual linked artifact, not only the question title.
4. Decide whether this is a real publication decision or a safe **Keep private** verification.

## The loop

1. **Agent → create the work privately on the origin.** Where cloud publish approval applies, requesting publication saves privately and creates a Publish / Keep private question. Do not use a real external publication as a connectivity test.
2. **Cloud Sync → carry the work and question.** On the other instance, find the question under Decisions and open the linked item. If it is absent, inspect sync state rather than asking the agent to create a duplicate.
3. **You → review and answer on either instance.** Check content, audience, and destination. Publish means publish; Keep private leaves it private.
4. **Sync → carry the answer back.** The origin executes the answer when it arrives. If it cannot act immediately, the question remains waiting and the answer is applied on a later sync; nothing is discarded.
5. **Reconcile any second answer.** The later answer wins. A later Keep private does not unpublish something an earlier Publish already made public, because you may have published it yourself since.
6. **Verify both sides.** On the origin, read the item's state and review outcome. On the answering instance, confirm the same decision is shown. Check the actual public/private state rather than relying on a toast.
7. **Close → leave a receipt.** Record origin, answering instance, choice, artifact link, and any pending sync. Do not leave an agent retrying after the result is already correct.

## You end with

The private or published origin item · one Decisions question and answer · the origin's recorded outcome · synchronized decision state on the other instance · a receipt naming any pending work.

## Customize

- Choose which instance is the origin for each body of work.
- Keep publication approval required, or deliberately permit it per trusted key where the paid environment supports that choice.
- Use Keep private for the first end-to-end proof.
- Use text links and plain-language choices so the loop needs no color, animation, or pointer-only interaction.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

One answer given on either instance is visible on both, the origin has executed that same choice, and the item's actual public/private state matches it.

## Variants

- **Single instance:** answer at the origin; no sync proof is claimed.
- **Delayed origin:** the answer remains pending until a later sync executes it.
- **Two different answers:** the later choice wins, subject to the no-automatic-unpublish boundary.
- **Trusted publishing key:** bypass only when the environment and explicit per-key setting allow it; the default remains ask-first.

## If it didn't work

- **The question is missing on one side:** check the current sync lane and pending state; do not create a second item.
- **Your answer arrived but nothing happened:** check whether the origin is busy. The supported behavior is to keep the question waiting and act on a later sync.
- **The item stayed private after a Publish answer:** verify you are looking at the origin and that the answer has reached it.
- **Keep private did not unpublish:** that is the documented boundary. An earlier publication is not automatically withdrawn.
- **Both instances remind you:** notices are local to each Glassy; duplicate awareness is not evidence that two decisions were applied.

## Do not

- Do not publish something merely to prove sync works; use Keep private first.
- Do not assume keys, limits, notices, or public state sync because content and answers do.
- Do not claim the origin executed until its item and review outcome are read back.
- Do not create duplicates when a question is delayed.

## Agent prompt

Use [prompt.md](prompt.md). The agent must identify origin and capabilities, keep the work private by default, avoid duplicates, and report sync state. It must not choose Publish for you or claim execution before the origin read-back.

## Evidence

See [TESTED.md](TESTED.md). This card is source-reviewed only. No paired-instance run, synced answer, origin execution, or target-user observation has been performed. It remains a draft/HOLD until those exact behaviors pass.
