# Cleanup and residue

## Purpose

Leave the workspace as you found it, minus the artifacts the workflow promised, and account for everything in between.

## When to use

- After any run that created data, especially a test run.
- After a workflow that made a board, a note set, a capture set, or a set of assignments.
- Before finishing a session in someone else's instance.
- Before handing the instance to the next person.
- Whenever the workflow's card names a cleanup step.

## Inputs

| Input | Notes |
|---|---|
| What was created | Every artifact this run made, with its reference code. |
| What was changed | Items edited, shared, published, or moved. A changed item is residue too. |
| What the workflow promised | The artifacts that must survive. |
| What the person wanted | Anything they asked to keep, even if the workflow did not promise it. |
| Who else is affected | Other people, groups, assignments, and notifications that now point at something. |

## Procedure

1. **List every artifact the run touched, before you clean.** Create, update, share, publish, assign, notify, archive, delete. Keep the list as you go — reconstructing it afterwards is not possible.
2. **Mark each one: keep, archive, or remove.** Keep the promised artifacts. Archive the working papers — finished but still wanted, and still findable. Remove the rest.
3. **Prefer reversible over destructive.** Archiving files something away without losing it; deleting does not. Where the product offers an archive lane, use it and say what was filed.
4. **Remove in the right order.** Assignments and notifications point at items; shared items point at items. Undo the pointers first, or you leave a reference to something that no longer exists.
5. **Do not remove the evidence.** The artifact that proves the workflow worked is not residue — it is the deliverable of the review. Removing it makes the run unrepeatable and unverifiable.
6. **Clean up the mechanism, not just the data.** A scheduled job, a recurring check-in, a reminder, a board that refreshes itself: these continue acting after your session ends. If a test created one, remove or pause it, and say which.
7. **Revoke what you issued.** A key, a token, or a temporary permission created for the run does not stay because the run is over.
8. **Account for what you could not remove.** A file another person owns, an item outside your lane, a share you cannot reach. Name it and say why, rather than declaring the cleanup complete.
9. **Confirm by counting.** Relist the affected area and check that only the promised artifacts remain. Use [artifact-read-back](artifact-read-back.md) for the final state.
10. **Report the residue plainly.** What remains, where, and who can see it.

## Output

A cleanup record: what was created and what happened to each item (kept, archived, removed); what was changed and whether it was reverted; what recurring mechanisms were created and whether they were removed or paused; what could not be cleaned and why; and the final count.

## Check

- Does only the promised set remain, plus anything the person asked to keep?
- Is there no scheduled or recurring job left running that you started?
- Were no keys, tokens, or permissions left behind?
- Was the evidence preserved?
- Is every uncleanable item named, with a reason?
- Did you re-list to confirm, rather than trusting the cleanup calls?

## Common mistake

Deleting everything the run touched, including the artifact that proved it worked. The workspace is clean and the claim is now unverifiable. The deliverable and the residue have to be told apart before you start removing things.

## Used by

`clear-the-desk` · `capture-to-lesson` · `hand-off-with-a-receipt` · `invite-people-with-a-starting-setup` · `two-homes-one-operating-picture`
