# Agency team pulse

One calm weekly board for a small studio or team: active projects lined up along Monday to Friday,
who is blocked, and an optional founders-only switch that reveals budget and capacity notes without
sending everyone into daily status meetings.

![The "Agency team pulse" board, filled with made-up example data](../../assets/templates/agency-team-pulse.webp)

*The board, with made-up example data. [On a phone](../../assets/templates/agency-team-pulse-phone.webp).*

**For:** a small agency or team keeps losing mornings to status meetings because no one can see what
is moving this week, what is stuck, and where the team is stretched thin without mixing private
money notes into the shared view.

**You end with:**
- A shared note, **Weekly agency pulse**, tagged `agency-team-pulse`, listing this week's active
  projects, owners, target days, and blockers.
- An interactive board, **Agency team pulse**, tagged `agency-team-pulse-board`, drawing each
  project as a lit desk lamp along a Monday-to-Friday track with a **Staff view / Founders view**
  switch.
- Optional: a restricted **Founders** group holding the private cash-flow and margin note so staff
  never see sensitive pay or invoice details.

## What is inside

| File | What it is |
|---|---|
| [TEMPLATE.md](TEMPLATE.md) | The weekly note headings and the split between team and founder lines |
| [example.md](example.md) | A made-up ten-person design agency week with realistic projects |
| [board.html](board.html) | One self-contained responsive HTML board with a Staff / Founders view switch |
| [prompt.md](prompt.md) | What to give your agent to set up and refresh the board |
| [TESTED.md](TESTED.md) | What was run in browser checks and what has not been run yet |

## Private by default

Client invoices, staff pay, bank balances, and contract rates belong in a separate founders-only
note or group, never on the shared team board. The toggle inside the example `board.html` shows
how both views look visually; in a live multi-person Glassy, put real private numbers inside a
restricted group so staff accounts cannot read them at all.

## Works with

Both Glassy Cloud and a self-hosted Glassy. Sharing the board with a staff group and locking private
founder notes to a separate group require a self-hosted Glassy with People enabled. A solo founder
can still use it alone to check weekly delivery rhythm.

## Without AI

Copy the headings from [TEMPLATE.md](TEMPLATE.md) into a new note, fill in the five active items on
Monday morning, and update any stuck line by Wednesday afternoon. No agent is required.

## After a week

Every member can name the week's one blocked project in ten seconds without asking in chat, and the
daily stand-up either got shorter or disappeared.
