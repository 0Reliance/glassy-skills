# Overwhelm triage: the structure

Three parts: one short document you keep, one Triage list you keep using, and a Head emptied note
each time you empty your head. Copy each part as it is and write in place of the prompts.

---

## Part 1: the document

**Title:** Overwhelm triage: how I use it

```markdown
# Overwhelm triage: how I use it

## When I use it
When everything feels urgent and I cannot start.

## The four piles
- **Today:** must happen today. Three at most. The smallest next step.
- **Can wait:** matters, not today. Each has a date to look again.
- **Drop:** does not need doing. Kept under Dropped; I can bring it back.
- **Someone else's:** theirs to do. Each has who. I tell them myself.

## How many on Today
Three.
<!-- Change the number if a different one suits you. Fewer is fine. -->

## The next day
What is left on Today stays; nothing is lost. I keep it, move it to Can wait, or go through it
again. Things in Can wait come back on their date as "ready to look at again". They do not jump
onto Today by themselves.

## If an agent helps
It suggests; I decide. It never drops a thing or hands one to someone else without my yes.

## Where things are
- The Triage list is a note tagged `overwhelm-triage`.
- Each Head emptied note is tagged `overwhelm-triage-dump`.
- The board "Today, and what can wait" shows Today and Can wait.
```

---

## Part 2: the Triage list (one note, kept)

**Title:** Triage list
**Tag:** `overwhelm-triage`

```markdown
# Triage list

**Updated:** [date]

## Today ([date])
<!-- Three at most. The smallest next step. -->
- [ ]
- [ ]
- [ ]

## Can wait
<!-- One line each: the thing, then the date to look again. -->
- [ ] [thing]: look again [date]

## Someone else's
<!-- One line each: the thing, then who. Add "told" once you have told them. -->
- [thing]: [who]

## Dropped
<!-- Kept so nothing is lost. Move a line back up any time. -->
-

## Done
<!-- Optional. Move a line here when it is done, or just delete it. -->
-
```

When the date in **Today** is not today's date, the things under it are "still here from before".
Change the Today date to today's, and keep those things under a line `Still here from [their
date]:` inside Today, below anything new for today:

```markdown
## Today ([today's date])
- [ ] [new for today]

Still here from [the earlier date]:
- [ ] [thing left from that day]
```

Then choose for each: keep it for today (move it up, above the line), move it to Can wait, or go
through it again. When none are left, remove the line.

When an agent suggests a sort, it adds this section at the top until you answer, then removes it:

```markdown
## Suggested sort (not used yet)
<!-- Nothing below has moved. Say "use it" or change any line. -->
**Today:** ...

**Can wait:** ... (look again [date])

**Drop (needs your yes):** ...

**Someone else's (needs your yes):** ... ([who])
```

---

## Part 3: Head emptied (one note each time)

**Title:** Head emptied [date]
**Tag:** `overwhelm-triage-dump`

```markdown
# Head emptied [date]

<!-- Everything on your mind, as it comes. One per line if you can; a jumble is fine.
     Do not sort here. Leave it as you wrote it. -->
```

If you saved a voice memo in Glassy instead, that memo is your Head emptied. You do not need
both.
