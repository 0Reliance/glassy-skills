---
name: ask-your-library
description: Ask a question across your own PDF and Word files, and get an answer that names the file and the page. Use when the answer is somewhere in manuals, policies, papers or project files. To bring outside sources together into a brief, use question-to-brief.
compatibility: Glassy 2.85.0 or later, on Glassy's cloud, in Glassy Desktop or on a Glassy you run. An agent is optional and needs read access, plus write access to save the answer.
metadata:
  status: draft
  family: research-synthesis
  works_with: cloud,self-host
  requires: agent-optional
  capabilities: search,documents,notes
  time_minutes: "10"
  risk: low
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-12-26"
---
# Ask your library

## Promise
I have the answer from my own files, and I can open the page it came from.

## For
You have a question, and the answer is in a PDF or Word file you already own: a manual, a policy, a paper, a project's rules. To compare outside sources and write them up, use [Question to brief](../question-to-brief/SKILL.md).

## Works with
Glassy's cloud, Glassy Desktop and a Glassy you run. The search works without an agent. An agent can do the reading and write the answer down for you.

## Where in Glassy
Documents · Search · Notes

## Choose your way
| Situation | Do this |
|---|---|
| No agent | Search in your own words, open the result, read the page |
| An agent can read and write | Give it the prompt; you check the page it names |
| Several people need these files, on a Glassy you run for several people | Share the folder with the group; each person and their agents can then find what is in it |
| The PDF is a scan with no text in it | Glassy keeps the file, but search can't read it; open it and look |

**Default:** search yourself first. Ask an agent when the answer takes more than one page or you want it kept.

## Before you start
1. Your files are in **Documents**. Add them with **Add files**, or drop them onto the page.
2. Each one shows its page count and no longer says it is being read.
3. One question, in your own words.

## The loop
1. **Search → ask in your own words.** You don't need the file's exact wording. A PDF result shows the page and the sentence.
2. **Open → go to the page.** The result opens the PDF there. Read a little before and after.
3. **Decide → is it the right file?** Check the model, the year or the version on its first page. An old policy answers just as confidently as the current one.
4. **Keep → write a short note.** The answer first, then the file's name, the page, and the link to it.
5. **Check → open the link in your note.** It should land on the page that says so.

## You end with
One note with the answer, the name of the file, the page number and a link that opens it. If no file answers the question, a note that says so and names where you looked.

## Customize
- One folder for each subject, such as house, work or course.
- How long the note is: one line, or the steps in full.
- Whether an agent may save the note, or only answer in the chat.
- **Access / presentation:** ask for the page's words as plain text, larger or shorter chunks, or to have them read aloud. The note keeps the same page and link.

## Done when
You open the link in the note and the page says what the note says.

## Variants
- **Compare two files:** ask the same question of both, and give each answer its own page.
- **For a group:** share the folder with a group on a Glassy you run for several people. People outside the group don't find those files.

## If it didn't work
- **Nothing found:** try one word that must be on the page, such as a part name or a code.
- **The file is there but never in results:** it may still be being read, or it may be a scan with no text.
- **The answer has no page:** ask the agent to read the page again and name it. Without a page, treat it as a guess.
- **Two files disagree:** keep both, with their dates.

## Do not
- Don't act on an answer about health, money, law or safety before you read the page yourself. This finds words in your own files. It is not medical, legal or financial advice.
- Don't put passwords, ID numbers, or full card or account numbers in the note.
- Don't let an agent answer from memory when you asked about your files.

## Agent prompt
Use [prompt.md](prompt.md).

## Evidence
See [TESTED.md](TESTED.md).
