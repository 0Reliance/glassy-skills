# Capability preflight

## Purpose

Establish, before you act, what this Glassy instance can actually do right now, and what it cannot.

## When to use

- Before the first write of any session that depends on a capability you have not confirmed in this run.
- After a product upgrade, an instance change, or a move between a hosted instance and your own machine.
- When a call returns a refusal and you are not sure whether the capability is missing or your call was wrong.
- Whenever a workflow's card lists capabilities in its metadata that you have not exercised in this instance.

Do not use it to explore. It is a short confirmation step whose output feeds the rest of the run.

## Inputs

| Input | Where it comes from | If absent |
|---|---|---|
| What this Glassy is and who you are on it | `glassy://status` over MCP: `agent` (your name, verified or not) and `instance` (cloud or self-host, your plan's limits, how publishing works, what Cloud Sync carries) | Use the full manifest below. If neither can be read, stop and ask which Glassy to use. Guessing an instance's capabilities is the failure this helper prevents. |
| The instance's full capability manifest | `GET /api/capabilities` on the Glassy's address (public, no key needed) when you can make web requests | Rely on `glassy://status`, the instructions Glassy sent when you connected, and the tool list your client shows. |
| The capabilities the workflow needs | The card's `metadata.capabilities` and the surfaces named in its route | Read the card again. A workflow with no declared capability cannot be preflighted; that is a card defect. |
| The acting identity | Named agent key, person's session, or shared key | A shared key collapses per-agent attribution and memory; note it and prefer a named key for anything that writes. |
| The plan row that applies | The manifest's `agentPolicy.rows` and its `rowRule` | Assume the most restrictive row until the manifest names one. |

## Procedure

1. **Read the status, then the manifest, once.** Read `glassy://status`; then, if you can, fetch `/api/capabilities` and note the `version` and the `deploymentLocality`. Do not quote a remembered tool count — the manifest is the count.
2. **Read what is mounted, not what is enabled.** A feature can be enabled in configuration and still have failed to attach. Where the manifest reports both a `mounted` flag and an `enabled` flag, the mounted one decides.
3. **Check the capability the step needs.** Read the specific block — notes, documents, search, uploads, reviews, agent identity, sync lane, People, vault, notifications. Do not scan the whole manifest and hope the needed fact was in it.
4. **Separate withheld from broken.** A capability the instance reports as withheld by design is a normal condition; write the card's fallback instead of trying to force it. A capability that reports an error is a fault: say so plainly and do the part of the step that does not need it.
5. **Check the identity block before the first write.** Confirm the mode, whether the key is scoped read or read-and-write, whether publishing is direct or asks first, and whether there is an expiry date. A write attempted under a read scope fails at the door, not at the write.
6. **Check the policy row against the plan.** Read the limit that applies to the action you are about to take — waiting questions, calls, notifications, keys. A refusal names the limit it reached; that refusal is the row talking.
7. **Check degraded lanes explicitly.** Search may answer by words alone when meaning search cannot run. A thin result with a `degraded` entry is not an empty result.
8. **Write the preflight down before acting.** List what you confirmed, what is withheld, what is degraded, and the fallback you chose for each.

## Output

A short preflight record naming: the instance and its version, the capability blocks that mattered, each capability as available / withheld-by-design / degraded / refused, the identity mode and scope you are acting under, the policy row that applies, and the fallback chosen for every non-available capability.

Keep it as a note or the first section of the run record. It is the receipt for every later claim that a step was possible.

## Check

Someone reading the preflight record can answer all four without asking you:

- Which capabilities did this step actually depend on, and were each of them available?
- For anything not available, what did you do instead, and is that fallback named in the card?
- Under which identity and scope did you act, and does the manifest allow that identity to write what you wrote?
- Which answer you received was degraded rather than empty?

If any of the four needs a guess, the preflight is incomplete.

## Common mistake

Treating a missing capability as a bug in your call rather than a fact about the instance. The refusal is information: it names the limit or the missing scope. Adjusting the call and retrying it wastes the run and can produce a duplicate artifact — the first attempt may have created something before it was refused. Read the refusal, then re-run with the fallback.

## Used by

`give-your-agent-a-desk` · `know-the-limits-before-acting` · `one-agent-per-job` · `publish-without-a-surprise` · `give-an-agent-reach` · `work-here-answer-there` · `hand-off-with-a-receipt`
