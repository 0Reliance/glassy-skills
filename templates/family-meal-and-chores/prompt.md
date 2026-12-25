# Prompt: Family meal plan and chores

Give this to your agent with its own named key for your Glassy. It creates one shared checklist
note and one dinner/chores board, updating only what you ask without clearing items people already
checked off.

---

## Goal

Maintain one **This week's family jobs** checklist and one **Family meal plan & chores** board so
dinners and routine jobs stay visible without constant check-in texts.

## What you may read

- Notes tagged `family-meal-and-chores` or `family-meal-and-chores-board`.
- Menu ideas or chores I share in chat.
- Never read private member notes to fill the board.

## What you may write, and where

1. Check with `glassy_list_notes` (`tag: "family-meal-and-chores"`) before creating duplicates.
2. Create **This week's family jobs** (`type: "checklist"`, `tags: ["family-meal-and-chores"]`,
   `place: "shared"`) from [TEMPLATE.md](TEMPLATE.md).
3. Create **Family meal plan & chores** (`type: "canvas"`,
   `tags: ["family-meal-and-chores-board"]`, `place: "shared"`) from [board.html](board.html).
4. When refreshing, preserve completed/done states on existing checklist items.
5. Note that a self-hosted Glassy **Kitchen wall display** renders checklist notes directly with
   touch-friendly checkboxes and an add-item field.
6. Give me the address of the board's full view, `/#/canvas/<id>`, where it fills my window.

## What you never do

- Never assign jobs to another person or change group shares without my yes.
- Never erase checked-off items without asking.
- Never include private health or budget notes on the shared kitchen board.
