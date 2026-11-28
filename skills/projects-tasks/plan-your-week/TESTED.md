## TESTED



Proxy run, 2026-11-11, Glassy 2.65.19, runner Hermes-pozicontrol — an agent acting as a first-time user in a
populated workspace.

| Step | Result |
|---|---|
| 1 checklist note | **PASS** — created as `type: checklist`, 366 chars, tag `week` accepted |
| 2 this week's calendar | **PASS** — 64 events returned; the week's fixed commitments were readable |
| 3–4 three outcomes + actions | **PASS** — written back and read back intact |
| 5 find it by description | **PASS** — "what did I decide to get done this week" returned the note, rank 1 |
| 7 Friday close | **NOT RUN** — needs a week |

**Time:** about 3 minutes to the point where the note existed and was fillable; the twenty minutes the card
promises is for thinking, not clicking.
**Awkward:** a populated calendar returns a lot of events, so step 2 needs the "only fixed commitments"
instruction emphasised — without it, the note becomes a second calendar. The test note was deleted after
the run (`deleted: true`, Trash for 30 days).

## 2026-11-27 formal revision — NOT A RERUN

The independent review found that the original card's checklist-with-prose-headings did not match the
artifact Glassy checklist notes represent. The local card now uses a **text note**, makes calendar
connection optional with a manual route, adds reduced-time and group routes, corrects the shared-account
assumption, and links an exact agent prompt. Static validation passes. The corrected text-note loop,
calendar variants, agent prompt, reduced route, and weekly close remain **NOT RUN**. This is not a current pass.
