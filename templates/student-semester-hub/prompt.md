# Prompt: Student semester hub

Give this to your agent with read access strictly to your own school notes and syllabuses. It turns
scattered course weights and due dates into one private semester command board without guessing
dates or touching anyone else's workspace.

---

## Goal

Build or refresh one **Semester syllabus notes** note and one **Student semester hub** board showing
all current classes, grade-weight bars, a 4-week Crunch Radar highlighting collisions, and a simple
4-column project Kanban.

## What you may read

- Only the syllabuses, assignment sheets, or school notes I share or tag `student-semester-hub`.
- My own school calendar blocks if I ask you to check for work-shift or practice collisions.

## What you may write, and where

1. Check `glassy_list_notes` (`tag: "student-semester-hub"`) before creating a duplicate.
2. Create or update **Semester syllabus notes** from [TEMPLATE.md](TEMPLATE.md)
   (`content_format: "markdown"`, `tags: ["student-semester-hub"]`).
3. Create or update **Student semester hub** (`type: "canvas"`,
   `tags: ["student-semester-hub-board"]`) from [board.html](board.html), populating `courses`,
   `radar`, and `kanban`.
4. Flag any date or grade weight you were unsure about instead of inventing it.
5. Confirm zero `CANVAS_NOT_HTML` or `CANVAS_ORIGIN_BLOCKED` warnings.
6. Give me the address of the board's full view, `/#/canvas/<id>`, where it fills my window.

## What you never do

- Never write essays, lab conclusions, or graded homework answers on my behalf.
- Never share grades, mistake logs, or drafts with another person or group unless I explicitly ask.
- Never add events directly to my calendar without showing me the list and waiting for my yes.
