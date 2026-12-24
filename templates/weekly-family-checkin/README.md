# Weekly family check-in

One recurring question for a household or small team — every Sunday at 6 PM, or whichever day fits
— gathering everyone's highlight, ride or help ask, and dinner or plan vote onto one shared board.

![The "Weekly family check-in" board, filled with made-up example data](../../assets/templates/weekly-family-checkin.webp)

*The board, with made-up example data. [On a phone](../../assets/templates/weekly-family-checkin-phone.webp).*

**For:** a household or small team wants a low-friction weekly check-in where everyone answers the
same short question and reads the answers together without chasing group chats.

**You end with:**
- A note, **Weekly check-in log**, tagged `weekly-family-checkin`, keeping the recurring question
  and dated answers together.
- A responsive board, **Weekly family check-in**, tagged `weekly-family-checkin-board`, showing the
  current week's answers side by side with clear next steps.
- On a self-hosted Glassy with People enabled: a scheduled `Check-ins` prompt pointing directly at
  your household group.

## What is inside

| File | What it is |
|---|---|
| [TEMPLATE.md](TEMPLATE.md) | The recurring question, log note, and answer format |
| [example.md](example.md) | Four made-up Sunday answers showing how the board reads |
| [board.html](board.html) | Self-contained HTML check-in board (empty state + live grid) |
| [prompt.md](prompt.md) | Agent prompt to set up the note, board, and weekly summary |
| [TESTED.md](TESTED.md) | Studio run record on Glassy 2.82.2 and what is not yet run |

## Private by default

Ask only practical shared-week questions (highlights, ride needs, help asks, meal votes). Keep
personal reflections, school grades, and private health topics out of the group board.

## Works with

Both our cloud and a self-hosted Glassy. Automatic weekly notifications and native `Check-ins`
boards require a self-hosted Glassy with People enabled. Pairs directly with the
[weekly-group-check-in](../../skills/household-family/weekly-group-check-in/SKILL.md) workflow.

## Without AI

Open **People → Check-ins** on a self-hosted Glassy, pick your group and schedule, and let answers
collect on one board automatically. Or copy [TEMPLATE.md](TEMPLATE.md) into a shared note.

## After a week

Everyone answered the prompt in under two minutes, and at least one ride conflict or dinner vote
was settled before Monday morning.
