# Accessibility review

## Purpose

Check that the loop is completable by the person who stated the access needs, and that no route depends on one mode of interaction.

## When to use

- After a workflow's artifacts are written, before the work is declared done.
- Before a card's evidence claims the access needs it names.
- When a person states a need about presentation, interaction, or input.
- Before a board, recording, video, or document is handed to a group.

## Inputs

| Input | Notes |
|---|---|
| The stated needs | Only what the person actually stated. Never inferred from how they write. |
| The artifacts | Everything the workflow produced, including media and boards. |
| The steps | Every action the person has to take, in order. |
| The interaction paths | Which routes a person can take: keyboard, pointer, voice, text, read-only. |
| The claim the card makes | If the card claims to support a need, that claim is what is under test. |

## Procedure

1. **Start from the stated needs, and only those.** If the person said they work by voice, review the voice path. If they did not state a need, do not assign one. A review that invents needs produces a checklist nobody asked for and misses the ones that were stated.
2. **Check the steps, in order, for one complete route.** Take one route end to end without relying on a mouse, without relying on sound, and without relying on colour alone. Where a step can only be done one way, name it.
3. **Check the labels.** Every control, link, and field has a name that says what it does. Icon-only controls with no accessible name are a barrier, and an unlabelled control cannot be found by a screen reader at all.
4. **Check that guidance comes before the action.** A person should not have to trigger an error to learn how to do the thing. Where the only guidance is an error message, say so.
5. **Check the media.** Every recording has a transcript or a written alternative. Every board has a text equivalent of what it shows. Every image has alt text that describes the content, not the file.
6. **Check that colour and position are not the only signal.** A state shown only by colour, a column order that carries meaning, a chart readable only by hue — each is a barrier that a person using a screen reader, a monochrome display, or a monochrome print cannot pass.
7. **Check that the outcome is unchanged by the mode.** The person asked for a different presentation, not a different result. Verify the same artifact, the same completion condition, and the same recovery path exist on every route.
8. **Check the person's place in the process.** On a long loop, can they tell where they are, what is done, what is left, and how to return to where they were after an interruption?
9. **Check the alternatives are real, not token.** Fewer choices must still reach the outcome; voice must still be able to reach the outcome; a text-only route must not drop a step.
10. **Record the limits honestly.** A check performed by someone without the need is not evidence about that need. Say who ran it and what they could and could not experience.

## Output

A review note listing, per stated need: the route checked, what passed, what failed, the fix applied or proposed, and what remains unverified. Plus the cross-cutting findings — labels, guidance order, media alternatives, colour dependence, place-in-process — each with the artifact it applies to.

## Check

- Was every stated need tested on a route a person using that need could actually complete?
- Does every artifact have a text equivalent?
- Does any step depend solely on colour, pointer precision, sound, or memory of an earlier screen?
- Is the completion condition identical across modes?
- Is the reviewer named, with the limits of what they could experience stated?

If the reviewer could not experience the need themselves, say so here rather than letting a passing check stand in for it.

## Common mistake

Rewriting a card around an assumed access need — "users with dyslexia need bullet points", "older users cannot use shortcuts" — instead of the need a person stated. Preferences are presentation choices; only a stated need changes the design. Offer alternatives without turning a preference into a user classification.

## Used by

`shared-screen` · `course-from-your-notes` · `recall-that-comes-back` · `capture-to-lesson` · `ask-the-group` · `meeting-to-movement`
