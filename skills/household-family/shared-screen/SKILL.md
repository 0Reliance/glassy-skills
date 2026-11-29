---
name: shared-screen
description: Put one intentionally shared board on a common display with limited tick/add actions. Use when a household or team needs a visible common list without opening the whole workspace.
compatibility: Check the running Glassy capabilities, People/seat setup, permissions, and sync support before acting.
metadata:
  status: draft
  family: household-family
  works_with: self-host
  requires: seat-pack,admin,shared-device
  capabilities: people,shared-screen,boards,pin,activity
  time_minutes: "25"
  risk: high
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---
# The shared screen

## Promise
The screen shows only what we chose, and people can use it without signing into my account.

## For
An admin creating a common display for a household, club, workspace, or team. This is not a general public website or a route to someone’s private notes.

## Works with
Self-hosted Glassy with People, an admin, and a shared device/display. Shared-screen access and PIN sign-in have separate limits and counters.

## Where in Glassy
People · Screens and devices · Shared board · PIN sign-in · Activity

## Choose your way
| Situation | Route |
|---|---|
| One common checklist/board | Create one shared screen for that board |
| People need their own decisions | They answer on their own devices, not through the common screen |
| Someone needs broader work | Use PIN sign-in if their member option allows it |
| The display should retire | Turn the shared screen off and verify access ends |

**Default:** choose the smallest fresh fixture that proves the stated outcome. Ask only for missing context that changes feasibility, safety, or route; do not infer roles or identity.

## Before you start
1. A self-host People setup, admin, and physical device.
2. One board intentionally suitable for everyone who can see the display.
3. Members who may use shared-device sign-in have that option and choose their own PIN.

## The loop
1. **Board → choose one existing board and inspect every linked item.** Remove nothing from the board to make the demo cleaner; choose another if it is not suitable.
2. **People → Screens and devices → add a shared screen.** Name the device/location in plain language.
3. **Scope → confirm the display shows only that board.** Tick/add/finish actions are limited to the shared board; questions stay on personal devices.
4. **Device → enable shared-device sign-in only for members who need it.** Each chooses a PIN; an admin never reads it aloud.
5. **Use → tick or add one harmless item.** Verify it lands on the backing note and appears for authorized viewers.
6. **Protect → understand the controls.** Wrong PIN attempts escalate through delays and eventual admin reset; wrong PINs, invites, and screen requests have separate counters.
7. **Retire → turn off the screen when finished and verify it no longer answers.** Record the admin action in activity.

## You end with
One scoped shared screen · one visible board · one verified tick/add action · revocable display record · audit evidence.

## Customize
- Choose board, device name, and location.
- Keep the board readable with large plain text and few actions.
- Use the same content in a text view if the display is not accessible to everyone.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when
The display exposes only the chosen board, a permitted action reaches the backing item, and turning the screen off ends the lane.

## Variants
- **Read-mostly display:** current shared information with minimal tick/add actions.
- **Shared device:** members sign in by PIN only when their options allow it.
- **Agent-assisted:** an admin’s agent may create the display only with the required reach and a visible audit record.

## If it didn't work
- **The screen requests are throttled:** use the separate counter behavior; do not assume sign-in is locked.
- **A board item did not change:** read the backing note and refresh the display’s normal polling cycle.
- **A member cannot use PIN:** check their member option and whether an admin needs to reset after repeated wrong attempts.

## Do not
- Do not put a private or linked sensitive board on a common display.
- Do not let the screen answer questions meant for a person’s own account.
- Do not leave the test screen active or share PINs.

## Agent prompt
Use [prompt.md](prompt.md) whenever an agent participates. The agent acts under its own named identity, respects People/reach/approval boundaries, reads back every artifact, and accounts for cleanup.

## Evidence
See [TESTED.md](TESTED.md). This is a source-reviewed draft. No multiuser or paired-instance run is claimed.
