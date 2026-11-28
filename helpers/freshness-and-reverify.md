# Freshness and re-verify

## Purpose

Notice when a claim, a card, or an artifact no longer matches the product it describes, and mark it honestly instead of letting it drift.

## When to use

- After a product upgrade, a capability change, or an instance change.
- Before repeating a run whose steps depend on a capability you have not checked recently.
- When an action behaves differently than the card says it will.
- Before republishing, re-teaching, or citing a card as current.
- On any schedule you have set for re-checking, however infrequent.

## Inputs

| Input | Notes |
|---|---|
| The claim or card | The specific statement that might now be wrong. |
| What it depends on | The capability, route, permission, or limit it relies on. |
| When it was last verified | The date and against which version. |
| What changed | The upgrade, the new plan, the changed configuration, the new instance. |
| The available evidence | The old evidence and whatever new evidence exists. |

## Procedure

1. **List the claims that depend on the product.** Separate them into three groups: those that depend on a named capability, those that depend on a route or limit, and those that depend on nothing but the person's own material. Only the first two can go stale.
2. **Check the manifest against those dependencies.** Which named capabilities changed, which were withheld, which mounts failed. Do not assume a change is additive; a capability can be removed or narrowed.
3. **Re-read the card for anything version-shaped.** A version number, a tool count, a menu path, a limit, a price, a plan tier. Each is a claim with a shelf life. A card that says "the current version" is still a claim about the current version.
4. **Classify what happened.** Unchanged — the old evidence stands. Changed but the outcome is the same — re-run the affected step. Changed and the outcome differs — the card needs an edit and the affected path needs re-running. Changed and the capability is gone — the card needs a fallback.
5. **Keep the old evidence.** Do not overwrite a dated record with a new one. Keep the historical evidence with its date, and add what the rerun found. The history is what shows the change happened and when the card last matched reality.
6. **Mark the state, not the prose.** A card whose product dependency changed is no longer current. Move it out of the published set, or mark it as needing re-verification, with the date and the reason. Do not quietly edit the wording so that it stays true.
7. **Re-run the smallest thing that proves the change.** One step, on fresh data, with the read-back that shows the new behaviour. A full rerun is not required to establish that one step changed; a full rerun is required before you re-claim the whole card.
8. **Update every dependent claim.** If the capability change affects a helper, a kit, a prompt, or a catalog entry, those change too. A fix to one card that leaves the shared helper stale has moved the problem, not solved it.
9. **Record the re-verification.** Date, what was checked, what changed, what was re-run, and what the current state now is.

## Output

A freshness note: the claims checked, what each depends on, whether it still holds, the evidence for that answer, what was re-run and what it produced, the new state of each affected card, and the date.

## Check

- Does every product-dependent claim have a date and a dependency named?
- Is the old evidence still present, with its original date?
- Has anything whose product dependency changed been moved out of the current set rather than quietly reworded?
- Has every dependent helper, prompt, or catalog entry been checked, not just the card?

## Common mistake

Editing the card to match the new product and calling it re-verified. Rewording restores the truth of the sentence and leaves the workflow untested. The sentence can be true and the loop broken. Re-run the step, then re-word.

## Used by

`know-the-limits-before-acting` · `clear-the-desk` · `review-before-publishing` · `work-here-answer-there` · `morning-page-refreshes`
