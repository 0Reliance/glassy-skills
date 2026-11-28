# Provenance and privacy

## Purpose

Make sure the right content reaches the right audience, and that private material does not leak through a route you did not consider.

## When to use

- Before anything becomes visible to someone other than the person.
- Before publishing, sharing, or assigning.
- Before an agent moves material between spaces.
- Before a workflow ingests material from a source you do not control.
- When deciding what a card is allowed to keep.

## Inputs

| Input | Notes |
|---|---|
| The content | What it is, and how sensitive it is: personal, another's, credential-bearing, or public already. |
| The audience | The person, a named group, everyone on the instance, or the public internet. |
| The permission | Read or edit. Both are consequential; edit is more so. |
| The instance lane | Shared, the agent's own space, or archive. |
| The source | Where the content came from, and whether it was trusted. |
| The visibility rules | What this instance and plan allow, read from the manifest rather than assumed. |

## Procedure

1. **Classify the content before moving it.** Personal and about one person; about someone else; containing a credential or token; already public. The class decides the maximum audience, and no convenience raises it.
2. **Choose the lane first.** The agent's own space is for scratch and working state — it stays out of the person's everyday notes, search, and assistant. The working space is where the person works. Archive is for finished material that must stay findable. Choosing the lane after choosing the audience is how private content ends up in a search index.
3. **Read the visibility rules for this instance and plan.** Whether publishing is direct or asks first, whether sharing is available, whether image upload and People are enabled, what the limits are — all of it is in the manifest. A rule you assumed is not a rule.
4. **Set the audience and permission deliberately.** Read for reference material, edit only when the other person must change it. Share with a group rather than with every individual when the group is the real audience, so membership changes propagate.
5. **Check the content itself before it goes out.** A saved page can carry text that steers an agent. Look at what you are about to publish — including the parts you did not write.
6. **Check the derivative paths.** A board that links a private note, a digest that quotes a private conversation, a search result that surfaces a note in an agent's own space — each is a path out. Check the links, not just the artifact.
7. **Never move a secret.** Credentials, tokens, keys, and passwords stay out of notes, documents, boards, digests, memories, and answers. If a credential has appeared in an artifact, treat it as a leak: remove it and report it, using [correction-and-retraction](correction-and-retraction.md).
8. **Ask before sharing someone else's work.** Sharing another person's material, even inside the instance, is a decision that belongs to them or to the person who owns it.
9. **Record the audience with the artifact.** Note who it was shared with and with what permission, so a later reader can tell "visible to the household" from "visible to the internet".
10. **Verify after publishing.** Read back the public or shared state. A share that was requested and not applied is a silent failure with a real consequence.

## Output

A provenance line for each artifact: what it is, who can see it, with what permission, in which lane, where the content came from, and whether it was verified after publication or sharing.

For anything published or shared, also the check that confirmed the audience actually matches the intent.

## Check

- Is every item's audience the smallest one that needs it?
- Is anything in the agent's own space that should be in the working space, or the reverse?
- Does any published artifact quote, link, or embed something private?
- Does any artifact contain a credential?
- Is the shared state read back and confirmed?
- Could you list who can see each published item, right now, without guessing?

## Common mistake

Treating "shared" as the safe default. The working space is searchable and visible to the person's assistant and, on some configurations, to synced instances. Material that should be in the agent's own space until it is ready goes into the working space the moment the write is convenient.

## Used by

`publish-without-a-surprise` · `move-in-with-your-notes` · `give-an-agent-reach` · `two-homes-one-operating-picture` · `clear-the-desk` · `one-agent-per-job`
