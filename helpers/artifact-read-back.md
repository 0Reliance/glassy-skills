# Artifact read-back

## Purpose

Prove the artifact exists as written, by reading it back from the instance rather than trusting the write response.

## When to use

- After every write whose success the workflow promises. Every time, not occasionally.
- Before reporting completion to a person.
- Before citing a search hit in an answer.
- Before a board, document, or note is shared with other people.
- Whenever a write returns a warning code instead of an error.

Do not use it as a formality. A read-back that only checks "it did not error" catches nothing.

## When not to use

After a pure read, or after a write whose response already contains the exact body you wrote and the artifact is yours alone. Even then, a cheap read-back is cheaper than an unexplained artifact.

## Inputs

| Input | Notes |
|---|---|
| The identifier of the write | A short reference code is best; a title plus type is enough to find it. |
| What the card promised | The exact artifact shape, content, tags, links, and attachments. |
| Where the artifact should be visible | Lane, visibility, sharing, placement. |
| What the caller will claim | The sentence you are about to say. The read-back exists to make that sentence true. |

## Procedure

1. **Re-read the artifact with a read call.** Fetch it by reference code or identifier. Do not reuse the write response — it is the request's own view, not the stored one.
2. **Compare stored fields against the promise, field by field.** Title, body, type, tags, attachments, and the lane it landed in. A body stored as plain text when you meant markdown is still stored, but it is not what you promised.
3. **Check the links, not just the text.** If the artifact links to notes, documents, boards, images, or calendar items, open at least one of each link kind and confirm it resolves. A board whose cards point at nothing renders a picture of nothing.
4. **Read every warning code.** Warnings are the instance telling you the artifact was stored in a reduced form — a stripped tag, a blocked origin, content that is not markup. Report the warning in your summary; do not let it pass silently.
5. **Check the result is findable the way the workflow says it is.** If the card promises the person finds it by its reason line or by a tag, search for it that way. A search that finds it by title only proves less than the promise.
6. **Check the lane and the audience.** Confirm it is where you meant it to be and visible to whom you meant. A note created in the agent's own space is invisible to the person's everyday views, which is correct for scratch and wrong for a deliverable.
7. **Confirm the count.** If the workflow said three items, count three. A partial write leaves two and an error you did not read.
8. **Record the read-back** in the run record: what you fetched, which fields matched, which warnings came back, and what you could not verify.


## Before you replace a text

`content` replaces the whole body of a note or document, and the person may have typed since you read it.

1. Read the item just before you change it. Keep the `version` that comes back.
2. Send your whole new text with that `version` as `base_version`.
3. If Glassy says the text changed or that you have not read it, nothing was saved. Read it again and make the change in the words that are there now. Never send the old text a second time.
4. To add to a document, send `append` instead. It keeps everything already there.

Renaming, tagging or adding a line does not count as reading. A board is a note, so the same steps apply before you rewrite its page.
## Output

A read-back record stating, per artifact: identifier, shape and type, lane, whether the stored content matches the promise, whether links resolve, warnings returned, and how it was confirmed findable.

One line per artifact is enough. The record exists so that a later reader does not have to re-derive it.

## Check

- Can you point at the stored artifact — not the write response — and show the promised content in it?
- Do all links resolve?
- Is the artifact visible to the audience the workflow promised, in the lane it promised?
- Did you find it the way the workflow says the person will find it?
- Are the counts right?

If you cannot show the artifact, do not report it. Report that it could not be verified, and say which part failed.

## Common mistake

Treating a successful write as proof of content. The write confirms that a row exists. It does not confirm that the body stored intact, that a tag survived, that an image resolved, that the board renders, or that the item is where the person will look. Every one of those is a separate fact with a separate read.

A second, commoner mistake: reading back and checking only the title. The title is the field most likely to be right and the least likely to be the thing that matters.

## Used by

`capture-without-sorting` · `one-board-for-one-project` · `publish-without-a-surprise` · `review-before-publishing` · `hand-off-with-a-receipt` · `capture-to-lesson`
