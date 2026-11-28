# Propose, confirm, act

## Purpose

Turn a consequential action into a decision the person actually made, before the action happens.

## When to use

- Before anything that publishes, deletes, spends, shares with other people, changes shared or administrative state, or overwrites work that is not yours.
- Before a change to work someone else owns, even if it is small and reversible.
- Whenever the workflow's card says the person makes the call.

Do not use it for work in the agent's own space, for changes the person explicitly delegated in this session, or for a notification that needs no answer.

## Inputs

| Input | Notes |
|---|---|
| The action | One sentence, in the form "I will do X to Y". |
| Why it is consequential | The consequence the person would want to weigh: who sees it, what it costs, what cannot be undone. |
| The choices | Two to ten distinct options. A free-text box is not a decision. |
| The consequence of each choice | One line per choice, stating what picking it commits to. |
| The artifact the decision is about | Note, document, or board, so the person can open it while answering. |
| Who may answer | The owner, or a group with a rule for how it resolves. |
| The approval boundary | The actions this person reserved for themselves, stated for this session. |

## Procedure

1. **Do the harmless half first.** Gather, draft, and stage the work in private. The decision should be about a concrete thing the person can open, not about a description of a thing.
2. **Check whether the instance already asks for you.** On some plans a publish is saved private and turned into a question automatically; on others it goes straight out. Read the manifest rather than assuming — this determines whether you ask or whether you report.
3. **Phrase the question so one of the choices answers it.** "Publish this?" with choices `Publish` and `Keep private` is a decision. "What do you think?" with free text is a conversation.
4. **Give every choice its consequence in its own field.** A consequence keyed to the wrong label is worse than no consequence, because the reader will trust the pairing.
5. **Put your reasoning in the context, not in the question.** The question stays short; the context holds what you tried, what is at stake, and why the choice matters.
6. **Link the artifact.** The person should be able to open the note, document, or board from the question.
7. **Require a comment on any answer that sends work back.** An agent told "changes requested" with no reason can only guess, and a second round trip costs more attention than the comment did.
8. **Set a deadline only when the decision is genuinely time-bound.** Give one a person can realistically meet. Past it the request expires and your fallback runs — so your fallback must be safe, not merely reasonable.
9. **Wait for the answer.** Poll for the status; do not act on an assumption that silence means yes. Silence is not consent, and "no answer" is a distinct outcome from "no".
10. **Act on the answer exactly.** Then report what you did, using [decision-receipt](decision-receipt.md) to record it.
11. **Withdraw what is no longer needed.** A question whose purpose has gone is noise in the person's queue. Withdrawing is refused once the person has answered, because their answer is the record.

## Output

- The **staged artifact** in a private state, ready to act on.
- The **question**, with its choices, per-choice consequences, context, linked artifact, audience, and rule — or, if the instance asks automatically, the equivalent question it filed.
- The **answer**, its comment if one was required, and who answered.
- The **action taken** in response, and the fallback that ran if the request expired.

## Check

- Was the consequential half performed only after an answer, or after an expiry you named in advance?
- Is every choice's consequence attached to the right label?
- Could the person have opened the artifact while answering?
- Did you act on the answer, or on your reading of it?
- Is there now a record of the outcome, and not just a record of the question?

If the action was taken before anyone answered, the trust ladder has been broken regardless of how good the outcome was.

## Common mistake

Asking permission for something already done. "I published it — is that okay?" offers the person no decision. Stage it private, ask, then act. The second mistake is asking a question whose choices do not differ in consequence, which forces a guess dressed as a choice.

## Used by

`run-a-decision-queue` · `the-trust-ladder` · `publish-without-a-surprise` · `ask-the-group` · `meeting-to-movement` · `draft-to-decision`
