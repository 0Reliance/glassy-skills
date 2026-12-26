# Agent prompt: Agency team pulse

Use this prompt with any agent connected to your Glassy.

```text
Set up the "Agency team pulse" template in my Glassy.

1. First check what my Glassy supports (notes, canvas boards, groups, tags). If sharing or groups
   are unavailable (for example on a solo account), keep everything in my private space and tell me.
2. Ask me for: this week's date, 3 to 6 active projects (project name, owner, target day Mon-Fri,
   status: Moving / Waiting / Needs review, and one next step), and whether I want a separate
   private founders note.
3. Never put bank numbers, passwords, or private salaries into the shared team note.
4. Create or update the note titled "Weekly agency pulse" tagged `agency-team-pulse` using the
   headings in TEMPLATE.md. If it already exists, read it first and pass `base_version`.
5. Create a canvas board titled "Agency team pulse" tagged `agency-team-pulse-board` using
   `board.html` populated with my real projects. Keep the inline SVG desk-lamp timeline and the
   Staff view / Founders view switch intact. Zero external URLs. The switch only hides words on the
   screen: anyone who can open the board can press it. So write "Kept in the founders note" in place
   of every money, margin and founder line. Real figures go only in my private note.
6. Read the board back to confirm HTML saved cleanly without `CANVAS_NOT_HTML` or
   `CANVAS_ORIGIN_BLOCKED`.
7. Give me a short receipt: note link, the address of the board's full view
   (`/#/canvas/<id>`, where it fills my window), what you kept private, and anything still blank.
```
