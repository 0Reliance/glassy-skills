# Evidence pack

## Purpose

Assemble the material another person needs to check a claim themselves, rather than believing you.

## When to use

- Before reporting a workflow complete to someone who will act on it.
- Before an independent reviewer looks at the work.
- Before publishing anything derived from a run.
- Whenever a card's card-level evidence is asked for.
- Before handing work to another agent or person.

## Inputs

| Input | Notes |
|---|---|
| The claim | One sentence: what is true, about what, verified how. |
| The artifact that carries it | The note, board, document, capture, or recording that exists. |
| The environment facts | Instance, version, plan row, identity, scope, permissions actually used. |
| The route taken | Which branch of the workflow ran, and why. |
| The checks performed | Every assertion you made, with its result. |
| The gaps | What you did not check, and what you could not check. |

## Procedure

1. **Write the claim first, in one sentence.** Everything in the pack either supports that sentence or is not in the pack. A pack that supports three unrelated claims is three packs.
2. **Name the artifact by its identifier.** A title is not a reference. The reader should be able to open the exact item.
3. **Record the environment.** Which instance, which version, which identity and scope, which plan row, which permissions. A claim without its environment cannot be checked against anything.
4. **State the route and why.** "The no-agent path ran because the person said they would rather type it" is evidence about the workflow, not just the run.
5. **Give each assertion a result and its evidence.** Assert something checkable — the artifact exists, the item count is three, the link resolves, the file hash matches — and attach the observed value. Do not assert "it worked well".
6. **Include the failures and the retries.** What went wrong, what the error was, what you did. A pack with no failures is either a lucky run or an incomplete one, and the reader cannot tell which.
7. **Separate what you checked from what you did not.** Name the checks that were not possible in this environment and what remains unproven. This is the line between proxy evidence and human evidence, and it must be visible.
8. **State the cleanup.** What you created, what you removed, what residue remains. Unaccounted residue is a finding, not a footnote.
9. **Keep it honest about who ran it.** If an agent ran it, it is an agent run. A proxy run is evidence about the steps; it is not evidence that a stranger can complete the task.
10. **Make it readable without you.** Someone who was not present should be able to open the pack, see what was claimed, check the claims, and reach their own verdict.

## Output

A pack, in one of two forms:

- **Inline**, in the response, when the claim is small: claim, artifact identifier, environment, route, assertions with results, gaps, cleanup.
- **As a record**, when the claim is large or will be reviewed later: a note or document containing the same fields, plus the artifact identifiers, stored where the reviewer will look.

Either way, the same eight fields. A pack with a field missing is a pack with a hole in it.

## Check

- Is there exactly one claim, stated in one sentence?
- Can a reader open each artifact without asking you which one it is?
- Is the environment recorded, including identity and scope?
- Does every assertion have a checkable result rather than an adjective?
- Are the failures, the gaps, and the cleanup present?
- Is it clear that an agent ran it, if an agent ran it?

If the reader would have to ask you a question to verify the claim, the pack is incomplete.

## Common mistake

Proving the step ran instead of proving the outcome. A trace of tool calls is evidence that the workflow was attempted. The claim is about the artifact and the person's result. Where the two differ, the pack must contain the artifact, not the trace.

## Used by

`review-before-publishing` · `capture-to-lesson` · `hand-off-with-a-receipt` · `reusable-asset-shelf` · `review-my-draft`
