---
name: lecture-to-study-notes
description: Turn a lecture or class you recorded with Listen into study notes you can revise from, with questions to test yourself and links to what you already know. Use after a lecture, a seminar, a talk or a training session recorded in Glassy.
compatibility: Glassy cloud or self-host. Listen is free on every Glassy. The words of a recording need a transcription you set up (your own key, or on your device); without one, the card still works from your own notes. An agent is optional.
metadata:
  status: draft
  family: learning
  works_with: cloud,self-host
  requires: agent-optional
  capabilities: listen,notes,documents,search,links
  time_minutes: "20"
  risk: low
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-30"
---

# Lecture to study notes

## Promise
"The lecture I sat through is now a page I can revise from: what mattered, what I still don't get, and questions to test myself, linked to the notes I already have."

## For
A student, or anyone learning from talks, who records a lecture with Listen and ends up with a long recording, a page of scribbles, and no time to listen again. If you want to turn many notes into a whole course, use course-from-your-notes. If you want what you learn to come back at the right time, add recall-that-comes-back afterwards.

## Works with
Our cloud, your machine, or your own server. Listen is free on every Glassy. With a transcription set up (your own key, or on your device), the recording's words carry their times, and an agent reading the Listen note gets what was said and what you wrote, in time order, with your handwritten pages as pictures. Without a transcription you still have the recording and your notes, and the base loop works by hand.

Watch Listen at work first: [Record a lecture or meeting with Listen](https://www.youtube.com/watch?v=XdMi1rx_ndY) (1:41), with the steps on [Glassy Learn](https://learn.glassy.fyi/lessons/getting-started/12-listen-record-and-take-notes).

## Where in Glassy
Listen · Notes · Documents · Search · Links

## Choose your way
| If this is true now | Use this path |
|---|---|
| You recorded with Listen and have a transcription | Base loop, with or without an agent |
| You have no transcription | Work from your own notes; tap a stroke to hear the part you need |
| You only wrote by hand | Your agent reads the pages as pictures; check its reading of any formula or name |
| The lecture follows slides or a reading | Save them first, so the study page can link to them |
| You want an agent to draft it | The agent drafts; you mark what is wrong before you revise from it |

**Default:** the base loop, by hand or with an agent drafting, from one lecture at a time.

## Before you start
1. One lecture recorded with Listen, saved as a note. Default: today's.
2. The course or topic it belongs to, as a tag you already use. Default: the course name.
3. Twenty minutes, soon after the lecture, while you still remember what confused you.

## The loop
1. **Open the Listen note.** Use **Words** to read what was said, and tap your own strokes to hear the parts you marked. *Artifact: the lecture, open beside you.*
2. **Write the five things that mattered,** each in one sentence in your own words, with the time in the recording where it was said. *Artifact: five key points, each with a time.*
3. **Write what you still don't get,** as questions. "Why does the second step need the first?" beats "step 2??". *Artifact: your open questions.*
4. **Link what you already know.** Search your notes for each key point, and link the ones that connect. A point with no link is new to you; say so. *Artifact: links to your own notes.*
5. **Write five questions to test yourself,** with the answer folded below each, from the key points, not from trivia. *Artifact: five self-test questions.*
6. **Make it one study page:** a document titled with the course and date, holding the key points, open questions, links and self-test, and linking back to the Listen note. *Artifact: one study page.*
7. **Check it against the recording.** Pick two key points and play the recording at their times. If either is wrong, fix it before you revise from the page. *Artifact: two points checked.*

## You end with
One study page per lecture · five key points with times · your open questions · links to the notes you already had · five self-test questions · a link back to the recording · two points checked against it.

## Customize
- **How many key points** — default: five. Fewer for a short talk; never a transcript copied out.
- **Where it lives** — default: a document tagged with the course. A note works for a short talk.
- **The self-test** — default: five questions. Flashcard style or worked problems, if that is how you learn.
- **The open questions** — default: kept on the page. Send them to whoever teaches the course, if you choose.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when
You can close the recording and revise from the study page alone, and the two points you checked match what was said.

## Variants
- **A whole term** — one study page per lecture, all tagged with the course; then course-from-your-notes turns them into a path.
- **A talk or training at work** — the same loop; the self-test becomes "what I will do differently", one line each.
- **Notes only, no transcription** — write the key points from your notes and replay only the strokes you marked.
- **A group studying together** — on a self-hosted Glassy with people, share the study page with the group; each person keeps their own open questions.

## If it didn't work
- **The agent's key points are not what the lecturer stressed.** It summarized the transcript, not the lecture. Tell it which parts you marked, and have it start from your strokes.
- **A handwritten formula or name was read wrong.** Pictures of handwriting are read by the AI you chose and can be wrong. Correct it on the page; the recording stays as it was.
- **There are no words to read.** No transcription was set up. Add one in the Voice Studio, or work from your notes.
- **The page is as long as the lecture.** It became a transcript. Cut back to five points and your questions.

## Do not
- Copy the transcript onto the study page.
- Revise from a page you have not checked against the recording.
- Put other people's names or what they said in a question that will be shared, without asking them.
- Delete the Listen note; the study page links to it.

## Agent prompt
If an agent does any step of this card, use [prompt.md](prompt.md). It reads one Listen note, drafts the study page in your working space under its own name, and asks you before it shares anything.

## Evidence
See [TESTED.md](TESTED.md). Source-reviewed against the Listen documentation and the capability map; no run has been performed.
