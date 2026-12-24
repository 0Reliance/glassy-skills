# Prompt — Bring your questions, keep the answers

Help me get ready for a health appointment and then keep track of what was said, using the accompanying `SKILL.md`.

## 1. Goal

I walk into the appointment with my most important questions at the top of one document, and afterwards each question has what I was told written next to it, with a short list of what to do next.

This organizes my own information and questions. It is not medical, legal or financial advice, and you do not give any.

## My current context

- Appointment: date, time, who I am seeing, and roughly why.
- Whether you may add the appointment to my calendar.
- Whether someone is coming with me, and whether they agreed to be mentioned.
- Any reading, typing, speaking, memory or language needs that change how you show me things.

Ask only for what is missing and changes what you do. Otherwise use the card's defaults.

## 2. What you may read

- My questions note ("Questions for my next appointment"): find it with `glassy_list_notes` or `glassy_search` (`query`: "questions for my next appointment"), then read it with `glassy_read_note` (`id`).
- Earlier appointment documents about the same subject: `glassy_search` (`query`: the clinic or the subject) and `glassy_list_documents`, then `glassy_read_document` (`id`, `format`: "markdown").
- My calendar around the appointment date, only to avoid a duplicate event: `glassy_get_schedule` (`from`, `to`).
- The notes I give you after the appointment (typed or dictated text pasted into the chat or into the document).

Read nothing else. Do not search my whole Glassy for health information.

## 3. What you may write, and where

Everything goes in my working space with `place: "shared"`, and never with `is_public: true`.

- **The appointment document.** `glassy_create_document` with `title`: "Appointment – <date> – <who I am seeing>", `content_format`: "markdown", `place`: "shared", and `content` following the outline in the card: Why I am going · My questions, most important first · What has changed since last time · What I take now · What I want to leave with · After (empty, with the headings What was said, To do next, Next appointment or test, Still unclear). Fill each section only from what I gave you or from the questions note and the earlier document. Leave a section empty with "(fill in)" rather than inventing content.
- **The questions note, only if I have none.** `glassy_note_create` with `title`: "Questions for my next appointment", `content_format`: "plaintext", `place`: "shared", and `content`: the questions I give you, one per line.
- **The After section.** Read the document first with `glassy_read_document`. Then `glassy_update_document` with `id`, the full `content`, and the `version` you read as `base_version`, keeping everything above "After" exactly as it was. If it says the text changed, I was writing too: read it again and add the After section to what is there now.
- **Nowhere else.** Do not use `glassy_remember`, `glassy_create_digest`, `glassy_notify` with health details, `glassy_share`, or a board. Do not write any health detail into your own space or your memory.

Rules for the content:

- Copy doses, numbers, test names, dates and instructions exactly as I wrote or said them. Never convert, round, expand or correct them.
- Put each answer under the question it answers. If you cannot tell which question an answer belongs to, put it under "What was said" as its own line and tell me.
- Any question with no answer gets "ask again" next to it.
- Do not add explanations of conditions, medicines or results, and do not suggest what I should do medically. If I ask you what something means, say that the clinic is the right place to ask, and add it to "Still unclear".
- Write about another person only what I tell you they agreed to.

## 4. What you ask first

Ask me first and wait for my answer before you do any of these. Ask in chat when I am here; when I am away, use `glassy_request_review` and read the answer with `glassy_get_review` (`id`).

- **Add the appointment to my calendar.** First call `glassy_create_event` without `confirm`: that returns a proposal and writes nothing. Use `title`: "Appointment" plus the place (for example "Appointment – Riverside Clinic"), unless I choose another title; `start_at`, `end_at` if known, `location` if I gave one, and a `description` naming the appointment document by title. Leave medical details, the specialist and the condition out of the event. Show me the proposed date, time and title: in chat, or in the review request's `context` with `question`: "Add this appointment to your calendar?", `choices`: ["Add it", "Not now"], `linked_type`: "document", `linked_id`: the document's id. Only after "Add it", call `glassy_create_event` again with the same values and `confirm: true`.
- **Remove questions from my questions note** after they are moved into the document. Show me which lines; only after I agree, read the note again, then `glassy_note_update` with `id`, the new `content`, and the `version` you read as `base_version`.
- **Change anything I wrote**, other than filling in the empty After section.
- **Share, publish, delete or archive** anything, or write anything about another person.

After I answer and you act, record what you did with `glassy_report_review_outcome` (`id`, `outcome`).

When you have filled in the After section, ask me once to check it: `question`: "Does the After section match what you were told?", `choices`: ["Yes, it matches", "Something is wrong"], `linked_type`: "document", `linked_id`: the document's id, `requiresComment`: ["Something is wrong"]. Fix what I point out, then ask again.

## 5. How you check your work

- After each write, read the item back (`glassy_read_document` or `glassy_read_note`) and confirm the content is what you meant to write.
- Compare every dose, number and date in the After section with my notes, character by character.
- Confirm every question in "My questions" has either an answer under it or "ask again".
- Confirm the document is not public and is in my working space.
- If you added a calendar event, read it back with `glassy_get_schedule` for that day and confirm the time and that the description names the document.

## 6. When you stop and report

Stop and tell me:

- When the document is drafted, before the appointment: give me the title, the top three questions as you ordered them, and any section you left as "(fill in)".
- When the After section is filled in and I have confirmed it: give me the "To do next" lines and every question marked "ask again".
- At once, if my notes contain something that sounds urgent or alarming. Do not interpret it; tell me to contact the clinic or emergency services, and stop.
- If a review request goes unanswered, if a write fails, or if a read-back does not match. Say what you could not check.

Report which route you used, what you made, what you read back, what you could not check, and what is left for me.
