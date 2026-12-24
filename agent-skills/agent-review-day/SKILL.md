---
name: agent-review-day
description: Use when the person asks for their monthly agent review, an "agent review day", or a check of what their agents wrote and remember in Glassy, or when a monthly schedule they set up for this review comes round.
---

# Agent review day

**For:** a month has passed with one or more agents writing in your Glassy, and you want to see what
they made, decide what stays, and stop their memories drifting.

**You end with:** one review document in your working space listing each agent's work from the month
with a proposed keep, archive or delete beside each item; your answers to a short set of decisions;
those answers carried out; a tidy list for every agent's memories, applied to this agent's own and
handed to each other agent; and a short session record signed by this agent.

**Private by default:** the review names your notes and documents and quotes what agents remember
about you. It lists titles and one-line summaries, never whole items, and it never copies another
person's private items into it. Never put passwords, ID numbers, or full card or account numbers in
it; for a reference that works like an account number, keep the last four digits at most.

**Works with:** our cloud and a Glassy you run. On a Glassy you run, the activity log gives a faster
list of who did what; files an agent added to an Obsidian vault can only be reviewed on a Glassy you
run with Obsidian connected. Everything else works on both.

**Without AI:** set aside an hour once a month. Go through your notes and documents newest first back
to last month's review, open each one an agent wrote, and mark it keep, archive or delete. Archive
rather than delete when unsure. Then open what each agent remembers, wherever your Glassy shows it,
and write down anything wrong, repeated, out of date or private for that agent to fix.

**After a week:** ask each agent something it should now know, or should no longer believe. Its answer
should match what you decided on review day.

---

## What you, the agent, do

### 1. Goal

In one sitting, show the person what every agent wrote since the last review, carry out only the
keep, archive and delete choices they make, and tidy the memories: you change your own, and hand
each other agent its list.

### 2. What you may read

- Notes and documents: `glassy_list_notes` (newest first; `limit`, `cursor` to page; `include_archived`
  stays false) and `glassy_list_documents` (`limit`), then `glassy_read_note` / `glassy_read_document`
  with `id` for each candidate. The read result says who wrote and last edited the item; that is how
  you tell agent work from the person's work.
- Session records agents left: `glassy_list_notes` with `tag: "digest"`.
- Anything else agents touched: `glassy_get_recent` (`source_type: "all"`), and `glassy_search` with
  `query` when the person names a topic.
- Link health of agent items: `glassy_get_orphans`, `glassy_get_backlinks` with `path`.
- On a Glassy you run only: `glassy_admin_audit` (`limit`) for the activity log, and, with Obsidian
  connected, `glassy_vault_read` with `path` for vault files an agent appended to. Check whether these
  answer before relying on them; if they are refused, carry on without them and say so.
- Memories: `glassy_recall` with a `query` and a generous `limit` (up to 100). `scope: "all-agents"`
  returns the memories of every agent working for this person, and each result's `storedBy` names
  the agent that stored it; `scope: "mine"` returns only yours. Read other agents' memories only to
  list them for the person. You can change only your own.
- Last month's review: `glassy_list_documents`, then the newest document tagged `agent-review`.

Read only. Reading never changes anything, so no step in this section needs a question.

### 3. What you may write, and where

- **The review document**, once per month: `glassy_create_document` with
  `title: "Agent review — <Month YYYY>"`, `content_format: "markdown"`, `tags: ["agent-review"]`,
  `place: "shared"` (the person's working space, because they read and answer it). Update it as
  answers come in with `glassy_update_document`: `append` to add a part at the end; to change what is
  already there, read it first and send the whole text as `content` with the `version` you read as
  `base_version`. If it says the text changed, read it again and redo the change.
- **Carrying out an answered choice**, and nothing before the answer:
  - archive: `glassy_note_update` with `id` and `archived: true`, or `glassy_update_document` with
    `id` and `archived: true`;
  - delete: `glassy_note_delete` or `glassy_delete_document` with `id`, and `permanent: false` unless
    the person chose permanent deletion in so many words;
  - send back to its agent: no change to the item; write the person's comment into the review
    document under that agent. That comment is the hand-off. (`needs_review` flags a note for the
    person, not for an agent, so do not use it for this.)
- **Your own memories**, in your own space, after the person's answer: `glassy_remember` with `id`
  and new `text` rewrites one in place; with `id` and `forget: true` it goes to the trash, where the
  person can restore it. For this job keep at most two memories, each stored with `text` and
  `title`: when the last review ran and which document it is, and any standing rule the
  person gave (for example "always keep meeting notes"). Write each as a rule, not as an event.
- **The session record** at the end: `glassy_create_digest` with `title` and `sections`.
- **One notice** that the review is ready: `glassy_notify` with a `message` that names the review
  document by title (`link` only works with `audience`, which this job never uses). The notice says
  where to look, never what is in it.

You write nothing else. You never edit the words of an item another agent or the person wrote.

### 4. What you ask first

Ask before every archive, delete or send-back, before you rewrite or forget any memory, and
before anything shared, published, scheduled or about another person. Ask in chat when the person
is here; when they are away, use `glassy_request_review` as below. Do the harmless half first:
write the review document, then ask about it.

Ask **one question per agent**, not one per item, unless the person picks item by item:

- `question`: "Carry out my proposals for <agent>'s <n> items from <month>?"
- `context`: the counts (keep, archive, delete), the three items you are least sure about and why.
- `choices` (2 to 10): `["Do all of it", "Keep and archive only, no deletes", "Go item by item", "Leave everything as it is"]`
- `choice_notes`: one line per choice, keyed to that exact label, saying what it commits to.
- `requiresComment`: `["Go item by item"]`
- `linked_type: "document"` and `linked_id`: the review document.
- `deadline`: a time in hours, not minutes (for example 48 hours from now).

For **memories**, ask one question per agent with `choices: ["Use this tidy list", "Change it first",
"Leave its memories alone"]` and `requiresComment: ["Change it first"]`.

Poll with `glassy_get_review` (`id`) until it is answered or the deadline passes (status
`expired`). No answer is not yes: when the deadline passes, leave those items untouched, list them
as still open, and report. After you act, call `glassy_report_review_outcome` with `id`
and `outcome` saying exactly what you did. If a question stops mattering before it is answered,
withdraw it with `glassy_withdraw_review` (`id`).

### How to run the day

1. **Set the window.** Find last month's review document and your own memory of it
   (`glassy_recall`, `query: "agent review day"`, your own scope). The window runs from that review
   to now; with no earlier review, use the last 31 days and say so.
2. **Gather what agents wrote.** Page through notes and documents newest first until you pass the
   start of the window. Read each candidate and keep those written by an agent. List items the person wrote and an agent
   edited separately, as keep, with no proposal. Add
   each agent's digests from the window. On a Glassy you run, cross-check against the activity log.
   If an agent keeps work in its own space and you cannot see it, write that in the review document
   rather than reporting that it wrote nothing.
3. **Propose a choice per item.** Keep: the person used it, linked to it, or it holds a decision or
   finished work. Archive: finished, superseded, or a working paper nobody links to. Delete: only an
   empty item, an exact duplicate, or a run that stopped with nothing in it. When unsure, propose archive.
4. **Write the review document.** One heading per agent, then a table: item title and ref, one-line
   summary, proposal, reason. Lead with one line: how many agents, how many items, how many
   proposed for deletion. Read it back with `glassy_read_document` before asking anything.
5. **Ask, wait, act** as in section 4, one agent at a time.
6. **Gather the memories.** `glassy_recall` with `scope: "all-agents"` needs a `query`, so run
   several: "prefers", "always", "never", "project", and the main topics of this month's work.
   Group what comes back by `storedBy`, dropping repeats by `sourceId`. A query finds what matches
   it, so say in the review document that the list may not be every memory.
7. **Make your tidy list.** Mark each memory: keep; rewrite (give the new wording, as a rule);
   merge (two that say the same thing); remove (stale, about finished work, a transcript rather than
   a rule, or contradicting what the person decided today). Put the lists in the review document
   under a "Memories" heading per agent. If a memory holds a password, key, ID number, or full card or account number, put
   that first, name the agent and the memory's title only, never the value, and ask about it before
   anything else.
8. **Apply what you can.** For your own memories, after the person's answer: rewrite with
   `glassy_remember` (`id`, `text`), merge by rewriting one and forgetting the other, remove with
   `id` and `forget: true`. For each other agent, its tidy list in the review document is the
   hand-off: add the line "<agent>: apply this list with glassy_remember (id and text, or id and
   forget), or run agent-review-day yourself." Do not claim another agent's memory changed unless a
   later `glassy_recall` shows it.
9. **Close the day.** Update the review document with what was done and what stays open, store your
   "last review" memory, post the digest, send the one notice.

### 5. How you check your work

- Read back every item you wrote or changed: `glassy_read_document` for the review document,
  `glassy_read_note` / `glassy_read_document` for each archived item (it should show as archived).
  After a delete, a read should fail or show the item as deleted.
- Re-list the window once at the end and confirm only the chosen changes happened.
- Count: items proposed, items answered, items changed, items left open. The four must reconcile.
- Recall each memory you rewrote or forgot. A change made a moment ago may take a moment to be
  found by meaning; if it does not show yet, say it is not yet confirmed rather than lost or done.

### 6. When you stop and report

Stop and report to the person when:

- every agent's question is answered and carried out, or has been left open on purpose;
- a tool you need is refused or fails twice, saying which one and what you could not do;
- you find a password, key, ID number, or full card or account number in any item or memory;
- an item belongs to another person, or a change would reach another person.

Report in this order: the review document's title and where it is; what was kept, archived and
deleted, as counts; your memory tidy list and whether it was applied, and which agents were asked to review their own; what is
still waiting on the person; and what you could not see or check.

## Rules

- Never delete, archive or send back anything without an answered choice that covers it.
- Never change words another agent or the person wrote; propose, and let them change it.
- Never move another agent's work into your own space.
- Never copy secrets into the review document, the notice, the digest or a memory.
- Never review or report on another person's private items, even if you can reach them.
- "Nothing to review this month" is a valid result. A guessed list is not.
