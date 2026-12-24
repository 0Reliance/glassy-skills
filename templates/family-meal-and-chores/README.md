# Family meal plan and chores

One shared dinner rotation and household job board: seven dinners planned ahead, quick pantry
gaps, and jobs with one clear owner and due day that show up directly on each person's Today page.

![The "Family meal plan and chores" board, filled with made-up example data](../../assets/templates/family-meal-and-chores.webp)

*The board, with made-up example data. [On a phone](../../assets/templates/family-meal-and-chores-phone.webp).*

**For:** a household or shared home wants dinners and routine chores off everyone's mental load,
with zero "what's for dinner?" or "whose turn is it?" messages.

**You end with:**
- A shared checklist note, **This week's family jobs**, tagged `family-meal-and-chores`, ready for
  native Today assignments and a kitchen wall display.
- A responsive board, **Family meal plan and chores**, tagged `family-meal-and-chores-board`,
  showing the week's dinners beside active and completed jobs.

## What is inside

| File | What it is |
|---|---|
| [TEMPLATE.md](TEMPLATE.md) | The dinner rotation, grocery staples, and shared job checklist format |
| [example.md](example.md) | A made-up week of dinners and four assigned household jobs |
| [board.html](board.html) | Self-contained responsive HTML board (empty state + 2-column layout) |
| [prompt.md](prompt.md) | Agent prompt to build and update the plan without overwriting edits |
| [TESTED.md](TESTED.md) | Studio run record on Glassy 2.82.2 and what has not been run |

## Private by default

Keep only shared menus, pantry lists, and agreed chores here. Dietary medical notes, allowance
balances, or personal reminders stay private unless a person chooses to share them.

## Works with

Both our cloud and a self-hosted Glassy. Native job assignments (`Today → Assigned to you`) and a
PIN-free **Kitchen wall display** checklist view require a self-hosted Glassy with People
enabled. Pairs with [assign-it-and-let-today-carry-it](../../skills/household-family/assign-it-and-let-today-carry-it/SKILL.md)
and [shared-screen](../../skills/household-family/shared-screen/SKILL.md).

## Without AI

Copy [TEMPLATE.md](TEMPLATE.md) into a shared checklist note, add four jobs, and assign each item
directly in **People** (or display the checklist on a kitchen tablet).

## After a week

At least four dinners ran without last-minute takeout guesswork, and every chore showed a clear
owner and visible completion without reminders.
