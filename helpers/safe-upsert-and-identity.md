# Safe upsert and identity

## Purpose

Write so that running the step twice leaves the same state as running it once, and so that an update never becomes a duplicate.

## When to use

- Every write that could be repeated: a retry, a scheduled refresh, a second agent on the same job.
- Any workflow that maintains a standing artifact — a daily brief, a project board, a recurring summary.
- Whenever you are about to create something that might already exist.
- When reconciling a list against what is already stored.

## Inputs

| Input | Notes |
|---|---|
| The identity rule | What makes two records "the same thing". A title, a tag, a reference code, a date, a source URL. |
| The candidate | The record you intend to write. |
| The existing records | What is already there, found by a search on the identity rule. |
| The desired end state | The full intended content, not just the changed field. |
| The collision case | What to do when more than one match exists. |

## Procedure

1. **Define the identity rule before you write.** "A note titled exactly X, not archived" is a rule. "Something like X" is not. A rule that only you can apply is a rule that will duplicate on a later run.
2. **Search for the existing record first.** Use the identity rule as the search filter. Note that the archived items are excluded by default, so an archived match will not be found unless you ask for archived items too — decide deliberately whether an archived match counts.
3. **Choose the operation.**
   - No match → create.
   - Exactly one match → update that record in place.
   - Several matches → stop and report them. Do not pick the newest, and do not merge without a decision. The ambiguity is a fact about the data and the card may say how to resolve it.
4. **Write the update as a partial change.** Update fields that changed. A field you do not mention stays as it is; an explicit empty value clears it. A full rewrite of the whole body to change one line risks wiping content you did not read.
5. **Make it idempotent in effect.** After the second run, the record must look the same as after the first, except for a timestamp. If your write adds to a list — appending a bullet, a row, a card — then repeating it grows the list, and it is not idempotent. Decide what the second run should do: replace the list, replace the section, or skip because the content is already there.
6. **Replace, do not accumulate, for generated content.** For a brief, a digest, a board that is rebuilt each morning, the whole body is regenerated from source. Identify the record, then write the whole body.
7. **Keep the reference code.** The short reference code identifies an artifact more reliably than its title, survives a retitle, and is the handle to pass around instead of an opaque id. Use it wherever the tool accepts it.
8. **Read back after the write.** Confirm the record count did not grow unexpectedly and the content is what you intended. Use [artifact-read-back](artifact-read-back.md).
9. **Say which operation you took.** Record create, update, skip-because-current, or blocked-on-ambiguity. A run that silently updated an existing artifact has hidden a fact the person may want to know.

## Output

- The **operation performed**: create, update, skip, or blocked.
- The **record affected**, by reference code, and the identity rule that matched it.
- The **read-back**: the count before and after, and the content confirmed.
- The **ambiguity note** when several records matched: what you found and what you did not do.

## Check

- If you ran the whole step again with the same inputs, would the count and content be identical apart from a timestamp?
- Could you state the identity rule in one sentence someone else could apply?
- Did you handle the archived-items case deliberately rather than by omission?
- If several records matched, did you stop rather than guess?
- Is the reference code recorded for the artifact you touched?

## Common mistake

Using the title as identity and then retitling. The next run cannot find the record, creates a second one, and the person now has two artifacts that look the same. When you retitle something, keep the identity rule true — that is what a stable tag or reference code is for.

## Used by

`capture-without-sorting` · `daily-agent-brief` · `morning-page-refreshes` · `hand-off-with-a-receipt` · `remember-what-matters` · `weekly-group-check-in`
