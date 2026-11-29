# Renewals watch: a filled example

Everything below is made up to show the structure in use: the names, providers, dates and costs.
Today, in the example, is 2026-11-29. Eight lines: six fall in the next 60 days (one of them by
its notice date), one date has passed, and one comes later. Then one line an agent wrote from what the person said, the one
question it sent while the person was away, and the board.

---

## The note

**Title:** Renewals
**Tag:** `renewals-watch`

```markdown
# Renewals

Everything I pay for or hold that renews or runs out: subscriptions, contracts, insurance,
memberships, warranties, passports and licences. One line each.

## The list
- Website name (Lumen Domains) · renews 2026-11-20 · about 15 a year · their website, account page · reminder not wanted
- Streaming service (Streamline) · renews 2026-12-10 · about 11 a month · cancel in the app, account page · reminder set
- Kettle warranty (Brightline) · ends 2026-12-20 · came with the kettle · send the form in the box, with the receipt
- Home insurance (Harbour Mutual) · renews 2026-12-31 · about 310 a year, up from about 280 · phone them, or renew online · reminder set
- Photo storage (Cloudshelf) · renews 2027-01-08 · free until then, then about 3 a month · switch off in settings before the date
- Gym membership (Northfield Gym) · ends 2027-01-15 · about 25 a month · contract ends on its own; ask at the desk to carry on
- Phone plan (Tallbird Mobile) · renews 2027-02-03 · about 9 a month · text them or use their website · notice 30 days · for the spare phone
- Passport · ends 2027-04-02 · renewing costs about 90, not sure · the government's own website

## How I keep it
(as in TEMPLATE.md)

## Never in this note
(as in TEMPLATE.md)

## Not advice
(as in TEMPLATE.md)
```

---

## A line written by an agent from what the person said

**What the person said** (made up):

> "Add the photo storage thing. It's free until early January and then it's about 3 a month.
> It's on my card ending 0000 4417. You just switch it off in the settings."

**The line the agent added**, and what it told the person:

```markdown
- Photo storage (Cloudshelf) · renews 2027-01-08 · free until then, then about 3 a month · switch off in settings before the date
```

> "I added Photo storage. I read 'early January' as 2027-01-08; tell me the real date if you know
> it. I left out the card number, as the list never holds one. Do you want a calendar reminder two
> weeks before, on 2026-12-25? The title would be 'Renewal check: Photo storage'."

The person said "not sure yet", so the line has no `reminder` part, and the agent offers it again
at the next check.

---

## The one question sent while the person was away

On its weekly check the agent found four lines in the next 60 days with no reminder and nothing
in the calendar. It sent one question for the whole pass, not one per line:

- **question:** "Add calendar reminders for four renewals?"
- **context:** "Kettle warranty (Brightline) ends 2026-12-20: reminder on 2026-12-06, titled
  'Renewal check: Kettle warranty'. Phone plan (Tallbird Mobile) needs 30 days' notice before
  2027-02-03, so by 2027-01-04: reminder on 2026-12-21, titled 'Renewal check: Phone plan'. Photo
  storage (Cloudshelf) renews 2027-01-08: reminder on 2026-12-25, titled 'Renewal check: Photo
  storage'. Gym membership (Northfield Gym) ends 2027-01-15: reminder on 2027-01-01, titled
  'Renewal check: Gym membership'. Also, the date for Website name has passed; I will ask about
  it when you are next here."
- **choices:** `["add all", "none", "I'll pick in chat"]`
- **choice_notes:** `{"add all": "all four reminders go in your calendar", "none": "no reminders, and I will not ask again for these four", "I'll pick in chat": "nothing changes until we talk"}`
- **linked to:** the Renewals note

---

## The board on 2026-11-29

**6 things renew or end in the next 60 days, 1 of them within two weeks.**

**The date has passed (1)**: check what happened, then write the next date in the list, or take
the line out if it has stopped.

| Name | When | Cost · how · for · reminder |
|---|---|---|
| Website name (Lumen Domains) | Renews 2026-11-20: the date has passed (9 days ago) | about 15 a year · their website, account page · No reminder |

**Next 60 days (6)**

| Name | When | Cost · how · for · reminder |
|---|---|---|
| Streaming service (Streamline) | Renews 2026-12-10 (in 11 days) | about 11 a month · cancel in the app, account page · Reminder set |
| Kettle warranty (Brightline) | Ends 2026-12-20 (in 21 days) | came with the kettle · send the form in the box, with the receipt |
| Home insurance (Harbour Mutual) | Renews 2026-12-31 (in 32 days) | about 310 a year, up from about 280 · phone them, or renew online · Reminder set |
| Phone plan (Tallbird Mobile) | Notice due 2027-01-04 (in 36 days), 30 days before it renews 2027-02-03 | about 9 a month · text them or use their website · For the spare phone |
| Photo storage (Cloudshelf) | Renews 2027-01-08 (in 40 days) | free until then, then about 3 a month · switch off in settings before the date |
| Gym membership (Northfield Gym) | Ends 2027-01-15 (in 47 days) | about 25 a month · contract ends on its own; ask at the desk to carry on |

1 more comes later than 60 days from now, the next on 2027-04-02.

On the board itself, the streaming service is marked as within two weeks.
