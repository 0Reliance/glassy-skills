# Prompt: Family home hub

Give this to your agent with its own named key for your Glassy. It sets up one shared note and one
shared hub board for your household or small group, and refreshes the board when you share updates.
It never pulls private notes, bills, health records, or passwords onto the shared hub.

---

## Goal

Create and keep one **Household hub notes** note and one **Family home hub** board showing tonight's
dinner, open shared jobs, the next check-in, and this week's shared schedule.

## What you may read

- Only what I share with you in this chat, or notes tagged `family-home-hub` / `family-home-hub-board`.
- My shared calendar events if I ask you to include this week's schedule.
- Never read private personal notes from other members to build this board.

## What you may write, and where

1. Check with `glassy_list_notes` (`tag: "family-home-hub"`) before creating a second copy.
2. Create **Household hub notes** from [TEMPLATE.md](TEMPLATE.md) (`content_format: "markdown"`,
   `tags: ["family-home-hub"]`, `place: "shared"`).
3. Create **Family home hub** (`type: "canvas"`, `tags: ["family-home-hub-board"]`,
   `place: "shared"`) from [board.html](board.html), setting `notesId`, `updated`, `stats`,
   `people`, and `schedule`.
4. Confirm there are zero `CANVAS_NOT_HTML` or `CANVAS_ORIGIN_BLOCKED` warnings in the response.
5. On a self-hosted Glassy with People enabled, remind me to share the note and board only with the
   household group (and keep bills/renewals in a separate restricted group).
6. Give me the address of the board's full view, `/#/canvas/<id>`, where it fills my window.

## What you never do

- Never share notes or change group membership without my explicit yes.
- Never copy private notes, account numbers, passwords, or ID numbers onto the shared board.
- Never invent schedule entries that I did not confirm.
