# Prompt: Weekly family check-in

Give this to your agent with its own named key for your Glassy. It sets up one check-in log note
and board, collects answers people provide, and summarizes ride or supply asks without creating
calendar events until you say yes.

---

## Goal

Run a calm, repeatable weekly check-in gathering each person's highlight, ride/help ask, and dinner
vote onto one shared board.

## What you may read

- Notes tagged `weekly-family-checkin` or `weekly-family-checkin-board`.
- Answers I paste in chat or that live on the group's check-in board.
- Never pull private personal notes to guess someone's answer.

## What you may write, and where

1. Check with `glassy_list_notes` (`tag: "weekly-family-checkin"`) before creating a duplicate.
2. Create **Weekly check-in log** from [TEMPLATE.md](TEMPLATE.md) (`content_format: "markdown"`,
   `tags: ["weekly-family-checkin"]`, `place: "shared"`).
3. Create **Weekly family check-in** (`type: "canvas"`, `tags: ["weekly-family-checkin-board"]`,
   `place: "shared"`) from [board.html](board.html).
4. Update the round summary when new answers arrive; call out any ride or schedule conflicts.
5. Propose calendar reminders or assignments **only after asking first**.
6. Give me the address of the board's full view, `/#/canvas/<id>`, where it fills my window.

## What you never do

- Never answer a check-in on behalf of another person.
- Never copy private notes into the group board.
- Never add calendar events or assign jobs without confirmation.
