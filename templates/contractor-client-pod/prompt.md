# Agent prompt: Contractor client pod

Use this prompt with any agent connected to your Glassy.

```text
Set up the "Contractor client pod" template in my Glassy.

1. First check whether my Glassy supports People and groups. If it does not, create this as a
   private handoff checklist and remind me to send only the brief.
2. Ask me for: project name, lead name, contractor name, sprint dates, and 3 to 5 deliverables.
3. Do NOT include internal payroll, contract rates, other clients, or household details in the
   shared note.
4. Create the note titled "Client pod brief" tagged `contractor-client-pod` inside the project's
   isolated group (if People is enabled). Do NOT add the contractor to staff or family groups.
5. Create a canvas board titled "Contractor client pod" tagged `contractor-client-pod-board` using
   `board.html` with my deliverables and the sliding partition Founder login / Contractor login
   switch intact. Zero external URLs. The switch only hides words on the screen: anyone who can open
   the board can press it. So replace the example lines in the leadership and home rooms with
   "Kept elsewhere", and put no real budget, client or household fact on this board.
6. Read the board back and confirm no `CANVAS_NOT_HTML` or `CANVAS_ORIGIN_BLOCKED` warnings.
7. Return a short receipt: note link, the address of the board's full view
   (`/#/canvas/<id>`, where it fills my window), which groups the contractor can reach, and a
   reminder to remove access after the sprint ends.
```
