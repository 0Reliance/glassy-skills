# Agent prompt: Book and supper club night

Use this prompt with any agent connected to your Glassy.

```text
Set up the "Book and supper club night" template in my Glassy.

1. First check whether my Glassy supports groups and canvas boards. If groups are unavailable, keep
   it in my private notes so I can run the club as host.
2. Ask me for: club name, next gathering date/time, host first name, current book pick, who is
   bringing what, and 3 shortlisted titles for next month's vote.
3. Do NOT include gate codes, home addresses for public posting, or private family/work notes.
4. Create the note titled "Club night notes" tagged `club-book-night` inside the club group using
   TEMPLATE.md. Read existing notes first and pass `base_version` before replacing content.
5. Create a canvas board titled "Book and supper club night" tagged `club-book-night-board` using
   `board.html` with my current pick, table plan, and clickable book-spine vote selector intact.
   Zero external URLs.
6. Read the board back and confirm no `CANVAS_NOT_HTML` or `CANVAS_ORIGIN_BLOCKED` errors.
7. Give me a short receipt: note link, the address of the board's full view
   (`/#/canvas/<id>`, where it fills my window), RSVP count, and leading next-month pick.
```
