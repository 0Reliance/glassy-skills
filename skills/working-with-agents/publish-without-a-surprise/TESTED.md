---
title: publish-without-a-surprise — TESTED (source-reviewed, not run)
type: tested
status: draft
created: 2026-11-27
card: skills/working-with-agents/publish-without-a-surprise
review_state: source-reviewed
execution: not-run
gate: hold
reviewer: unassigned
tags: [glassy, skills, tested, agents, publish, trust, card]
---

# `publish-without-a-surprise` — TESTED (source-reviewed, not run)

**Gate decision:** **HOLD.** Source-reviewed only. Neither publish path — the ask, nor the per-key trust — has been run, so every claim about what goes public and who decides is unproven.

## Source review — what was read and what it supports

| Card claim | Source | Status |
|---|---|---|
| On cloud, an agent's publish is saved private and asked, and the person's answer does the publishing | Product source: where the instance's rule for publishing is "ask", the item is saved private and becomes a question with publish and keep-private choices, and the answer performs the publishing | supported by source |
| The question carries the item and a consequence for each choice | Product source: the publish question links the item and gives each choice its own one-line consequence | supported by source |
| The agent does not publish again afterwards | Product source: the answer performs the publish; the agent does not repeat the action | supported by source |
| A key can be allowed to publish without asking, and only the person can set that | Product source: a per-key publish setting is changed from the owner's own sign-in; an agent key cannot reach that route | supported by source |
| Publishing is not available on every plan | Product source: public sharing is a separate entitlement from the agent's publish rule, and the entitlement is checked at the moment of publishing | supported by source |
| A self-hosted instance follows its own rule, and its public window may be members-only | Product source: the appliance row publishes directly, and on a self-hosted instance the public window is forced to members-only | supported by source |
| Publishing is not attributed as an edit | Product source: the publish flag moves without crediting an editor, so a takedown does not credit the person | supported by source |
| Un-publishing is always allowed | Product source: the publish flag can be cleared | supported by source |
| The instance publishes what it supports in its capability manifest | Self-host agent brief: read the manifest; it names the lanes and limits | supported by source; live manifest confirmed a self-hosted instance publishes directly, and that a per-key publish setting exists |

**Not checked by source review:** the exact wording a cloud account shows when the plan does not include publishing; whether the per-key publish trust is offered on every plan whose entitlement permits publishing; the exact behaviour when the entitlement changes between the question and the answer; what a cloud account's public window exposes by default.

## User context exercised

None. No participant, no scenario, no run.

## Cases to run when this card is scheduled

1. **The ask path, cloud, plan includes publishing.** The agent writes privately and asks. Expected: the item stays private until the answer; the question shows the item and both consequences; the answer performs the publish; the agent does not publish again.
2. **The ask path, self-hosted.** Expected: the instance's own rule applies, and the card correctly states that the public window there is members-only. This is the case most likely to be written wrongly from cloud assumptions.
3. **No publishing entitlement.** Expected: the publish is refused with a message naming the reason, nothing goes out, and the agent reports the refusal instead of working around it.
4. **The per-key trust.** Set on one key only. Expected: that key publishes without a question; a second key still asks. Then revoke the trust and confirm the key asks again.
5. **First trusted publish reviewed.** Expected: the person reads what was published and can take the trust back. Record what the review looked like — this is the step the card claims prevents surprises.
6. **Keep private chosen.** Expected: the item stays private, is still findable, and can be published later by hand.
7. **A publish via a path that cannot ask.** Expected: the publish is refused rather than silently completed, and the fix stated is the path that can ask.
8. **Un-publish.** Expected: the item returns to private and stays findable.
9. **Near-miss trigger.** "Let my agent post to the web" should select this card. "Write a blog post" is a writing task and should not.

## Assertions to check on the run

| Assertion | How to check | Result |
|---|---|---|
| The promised artifacts exist and are reachable | Open the private item, the question, the published state | not run |
| Nothing was public before an answer | Check the item's public state before and after | not run |
| The question offered real choices with consequences | Read the question | not run |
| The answer, not the agent, performed the publish | Activity log: one publish action, after the answer | not run |
| The per-key trust affected only the key it was set on | Publish with the second key and confirm it asked | not run |
| Un-publishing restored the private state | Flip the flag back and re-check | not run |
| A refusal was reported, not worked around | Read the agent's report | not run |

## Human usability run

Not run. No participant has been shown what happens to an item before and after a publish decision, so the card's claim that the ask path prevents a surprise is untested by a person.

## Cleanup and residue

No artifacts were created; no run occurred. Nothing to clean up.

## Next gate

Run cases 1, 3, and 4 first. They cover the ask, the refusal, and the per-key trust — the three outcomes the card promises to distinguish. A cloud account is required for case 1; a self-hosted instance for case 2. Until then this card stays a draft.
