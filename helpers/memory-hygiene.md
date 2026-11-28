# Memory hygiene

## Purpose

Keep an agent's durable memory small, current, and worth having, so that what it recalls changes what it does.

## When to use

- Before storing anything new.
- At the start of a long task, when you recall what you already know.
- After a decision changes a standing preference or constraint.
- When a recalled memory turned out to be wrong or irrelevant.
- When a workflow's card says to teach an agent something durable.

## Inputs

| Input | Notes |
|---|---|
| The candidate memory | The sentence you are about to keep. |
| Does it change future behaviour | The test. If acting on it would not change anything you do next time, it is not a memory. |
| Whose scope it belongs to | This agent only, or every agent on the instance. |
| Whether it supersedes something | The memory it replaces, if any. |
| Whether it belongs in memory at all | Work the person should read goes in a note or a document; a session record goes in a digest. |

## Procedure

1. **Test it against future behaviour.** Ask: next week, when the same situation comes up, will this change what I do? If not, do not store it. A transcript of what happened is not a memory.
2. **Choose the right kind of record.** A durable fact about the person or the project goes in memory. Something the person should read and possibly edit goes in a note or document. A record of a work session goes in a digest. A question for the person goes in the review queue. A short ping needing no record goes as a notification.
3. **Write it as a rule, not an event.** "The person prefers a comparison of options before a recommendation" is memory. "On Tuesday the person asked for a comparison before I recommended" is an event, and the second one ages into noise.
4. **Scope it deliberately.** Store it for yourself by default. Share it across agents only when every agent needs it and the content is not sensitive to a role. A reviewer that inherits a publisher's preferences is a reviewer that cannot be trusted.
5. **Keep it in your own space.** Memory belongs to the agent that wrote it and stays out of the person's everyday notes, search, and assistant. The person can still see each agent's own space in their agent settings, so nothing is hidden from them.
6. **Search before you add.** If a near-duplicate exists, update it rather than adding a second version. Two memories that disagree are worse than one that is imprecise.
7. **Supersede, do not accumulate.** When a rule changes, replace the old one. A memory set with three versions of one preference is a memory set nobody can act on.
8. **Prune on a schedule and on signal.** Prune what has not been recalled, what contradicts the person's current stated preference, and what referred to a finished project.
9. **Remember that writing is not immediate recall.** Indexing runs after the write, so a memory written a moment ago may not be findable yet. Do not conclude from one failed recall that the memory is lost — but do not claim the memory works until you have recalled it in a later session and used it.
10. **Never store a secret.** No credentials, tokens, keys, or personal identifiers that the person did not ask you to keep.

## Output

- The **new or updated memory**, in rule form, with its scope, plus the identifier of the item it superseded if any.
- The **prune list**: memories removed and why.
- A note of anything deliberately **not** stored, and where it went instead.

## Check

- Read every surviving memory as a sentence. Would acting on it change behaviour? Any that would not get pruned.
- Does each memory state one rule, with no contradictions anywhere in the set?
- Is every memory scoped to the agent that needs it?
- Did you confirm a memory works by recalling it in a later session and letting it change what you did?
- Is there anything sensitive in there?

The final check is the one most often skipped: a memory count proves storage, not usefulness.

## Common mistake

Storing transcripts because they "might be useful later". A long session log is a poor memory — it is hard to recall selectively, it drowns the rules that matter, and it makes every recall return noise. Store the handful of rules, and keep the session record in a digest where it can be read deliberately.

## Used by

`remember-what-matters` · `house-rules-for-an-agent` · `one-agent-per-job` · `recall-that-comes-back` · `daily-agent-brief`
