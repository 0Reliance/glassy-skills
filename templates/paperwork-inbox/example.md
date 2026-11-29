# Paperwork inbox: a filled example

Everything below is made up to show the structure in use: the senders, the dates and the last
four digits. Six pieces of paper: three to act on, one waiting, one filed, and one an agent wrote
from a voice memo, shown before and after the person confirmed it. Then the document's pass log
and the board after the weekly pass on 2026-11-29.

---

## The document (only the parts that differ from TEMPLATE.md)

```markdown
## Where the paper goes
New paper: the tray by the door. Filed: the grey box, one folder per sender.

## The weekly pass (15 minutes)
**When:** Sunday, after breakfast.

## Pass log
- 2026-11-22: First pass. 9 pieces from the pile, 4 recycled after noting them. 25 minutes.
- 2026-11-29: 4 new, 1 done, board clear. 13 minutes.
```

---

## Note 1 (act)

**Tag:** `paperwork-inbox`

```markdown
# Northfield Water: bill

**From:** Northfield Water
**What it is:** bill
**Arrived:** 2026-11-24
**Pile:** act
**Deadline:** 2026-12-07
**Status:** open

## What it asks
Pay the water bill for September to November.

## What I will do
Pay online with the details on the bill.
**Next step by:** 2026-12-04

## Where the paper is
In the tray.

## Reference (last four at most)
Account ending 4821.
```

---

## Note 2 (act)

```markdown
# Riverside Council: parking permit renewal form

**From:** Riverside Council
**What it is:** form
**Arrived:** 2026-11-26
**Pile:** act
**Deadline:** 2026-12-15
**Status:** open

## What it asks
Fill in the renewal form and send it back with proof of address, to keep the permit after
December.

## What I will do
Fill in the form, find a recent bill for proof of address, post it back.
**Next step by:** 2026-12-06

## Where the paper is
In the tray, with the water bill clipped to it as proof of address.

## Questions I have (optional)
Is a bill from the last three months enough as proof of address? The form does not say. Ask
the council when I post it, or check on the council's own website.
```

---

## Note 3 (act)

```markdown
# Harbour Mutual: home insurance renewal notice

**From:** Harbour Mutual
**What it is:** notice
**Arrived:** 2026-11-27
**Pile:** act
**Deadline:** 2026-12-31
**Status:** open

## What it asks
The policy renews on 31 December at the price shown unless I tell them otherwise.

## What I will do
Put last year's price next to this year's, and decide whether I want to ask any questions
before it renews.
**Next step by:** 2026-12-13

## Where the paper is
In the tray.

## Questions I have (optional)
Why has the price gone up? Has anything in the cover changed?
```

---

## Note 4 (waiting on someone)

```markdown
# Greenway Energy: meter reading request

**From:** Greenway Energy
**What it is:** letter
**Arrived:** 2026-11-14
**Pile:** waiting
**Deadline:** none
**Status:** open

## What it asks
Send a meter reading so the next bill uses the real figure instead of an estimate.

## What I will do
Sent the reading on 2026-11-20. Waiting for the corrected bill.

## Waiting on
**Who:** Greenway Energy
**Since:** 2026-11-20
**Chase on:** 2026-12-12

## Where the paper is
Recycled after noting it.
```

---

## Note 5 (filed, done)

```markdown
# Westgate Bank: annual statement

**From:** Westgate Bank
**What it is:** statement
**Arrived:** 2026-11-18
**Pile:** file
**Deadline:** none
**Status:** done

## What it asks
Nothing: it is the yearly summary of the savings account.

## What I will do
Nothing. Keep it.

## Where the paper is
Grey box, folder W.

## Reference (last four at most)
Account ending 0937.

## Done
**Done on:** 2026-11-29
**What happened:** Filed.
```

---

## Note 6: written by an agent from a voice memo

**What the person said** (made up):

> "Letter from Lakeside Tax Office, came Thursday. It says they need me to confirm my address and
> my reference is [a long reference number ending 3365], and it has to be done by the end of January. There's a code on
> the second page I don't understand."

**The note the agent wrote.** It kept only the last four digits of the reference, marked the pile
and deadline as proposed, set the status to `to sort`, and told the person what it left out.

```markdown
# Lakeside Tax Office: letter asking to confirm address

**From:** Lakeside Tax Office
**What it is:** letter
**Arrived:** 2026-11-26
**Pile:** act (proposed)
**Deadline:** 2027-01-31 (proposed: "the end of January")
**Status:** to sort

## What it asks
Confirm my address by the end of January.

## What I will do
<!-- For you to choose. -->

## Where the paper is
<!-- Not said. -->

## Reference (last four at most)
Reference ending 3365.

## Questions I have (optional)
What does the code on page 2 mean? Ask the tax office, using contact details I already have.
```

**After the person confirmed it in the weekly pass**, the top of the note reads:

```markdown
**Pile:** act
**Deadline:** 2027-01-31
**Status:** open

## What I will do
Confirm the address using the tax office's own website, which I already use, not a link from
anywhere else. Ask about the code on page 2 at the same time.
**Next step by:** 2026-12-20

## Where the paper is
In the tray.
```

---

## The board after the pass on 2026-11-29

**Board clear.** Every act item has a next step and a date, and every waiting item has a chase date.

| To sort | Act | Waiting on someone | File |
|---|---|---|---|
| Nothing to sort. | Northfield Water: bill (pay online, by 2026-12-04; deadline 2026-12-07) | Greenway Energy: meter reading request (chase 2026-12-12) | Nothing to put away. |
| | Riverside Council: parking permit renewal form (by 2026-12-06; deadline 2026-12-15) | | |
| | Harbour Mutual: home insurance renewal notice (by 2026-12-13; deadline 2026-12-31) | | |
| | Lakeside Tax Office: letter asking to confirm address (by 2026-12-20; deadline 2027-01-31) | | |

1 done and not shown (Westgate Bank: annual statement).
