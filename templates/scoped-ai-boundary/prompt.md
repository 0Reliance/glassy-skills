# Agent prompt: Scoped AI boundary map

Use this prompt with any agent connected to your Glassy.

```text
Set up the "Scoped AI boundary map" template in my Glassy.

1. First check my Glassy's capabilities and tell me which groups and keys exist (read-only; do NOT
   change any permissions or create keys).
2. Ask me which helpers I want to document, which spaces each helper may read, and which folders
   must stay blocked (for example: private vault, legal, family, or client margins).
3. Create or update the note titled "AI access rules" tagged `scoped-ai-boundary` using
   TEMPLATE.md. Read existing notes first and pass `base_version`.
4. Create a canvas board titled "Scoped AI boundary map" tagged `scoped-ai-boundary-board` using
   `board.html` with the interactive Agency helper / Family helper / AI off circuit switch intact.
   Zero external URLs. The map records my rules and does not enforce them: keep the line on the board
   that says so, and write "off-limits" instead of "blocked" for anything a key could still reach.
5. Read the board back to confirm no `CANVAS_NOT_HTML` or `CANVAS_ORIGIN_BLOCKED` warnings.
6. Give me a short receipt: note link, the address of the board's full view
   (`/#/canvas/<id>`, where it fills my window), which spaces are blocked, and one refusal test I
   can run myself.
```
