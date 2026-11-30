---
name: find-it-when-you-forgot-the-title
description: Find a note, document, saved link, vault file, or voice memo you saved when you only remember what it was about — not what it was called — and prove it is the right one before you rely on it. Use when you know the material exists but cannot recall its name, when a search came back empty and you suspect the search, not the material, or when you need to reach something you filed under a tag you no longer remember using. Not for organizing what you find afterwards.
compatibility: Glassy cloud or self-host; the base loop needs no agent. Search covers notes, documents, Keep bookmarks, Obsidian vault files, and voice transcripts. Meaning search needs an available model; when it cannot run the answer degrades to word matches and says why, and the card includes the word-search route.
metadata:
  status: draft
  family: personal-knowledge
  works_with: cloud,self-host
  requires: none
  capabilities: search,notes,documents,keep,vault,voice,tags
  time_minutes: "10"
  risk: low
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# Find it when you forgot the title

## Promise

You find the thing you know you saved, by describing it, and you open it and confirm it before you use it.

## For

You remember what something was about, or who it was from, or what it was for — and not its name. You saved it months ago and now need it. You may also be in the situation where you searched, got nothing, and do not know whether the material is missing or the search was.

If the problem is that you never saved it in the first place, use **capture-without-sorting**. If you have the thing but want the pile around it tidied, use **reading-pile-you-can-see**.

## Works with

Cloud or self-host. **No agent is required.** One search surface covers notes, documents, Keep bookmarks, Obsidian vault files, and voice transcripts. Meaning search needs an available model; where it cannot run, Glassy answers with word matches and reports that state, and this card's word-search route covers the gap.

## Where in Glassy

Search · Notes · Documents · Keep · Vault Browser · Voice recordings · Tags · Archive

## Choose your way

| If this is true now | Use this path |
|---|---|
| You remember what it was about | Base loop below |
| Meaning search is unavailable or degraded | Word-search route: exact phrase, tag, type, and browse |
| You remember only where it lived | Scope the search to one source: notes, documents, Keep, vault, or voice |
| You remember only roughly when | Browse by tag or by date instead of searching |
| An agent may read your library | It runs several phrasings and reports candidates; you confirm which one is right |
| Several people hold the answer | Ask them in a shared note rather than searching their space |

**Default:** the base loop. Ask only for the fact that changes the route: whether meaning search is available, and whether you know roughly when you saved it.

## Before you start

1. **Name the memory you actually have.** One of: what it was about · who it was from · what you were going to use it for · where you saved it · when you saved it. Write down two of them.
2. **Write the description in a sentence, not a keyword.** "The thing about my landlord's email" beats "landlord email".
3. **Check whether meaning search is available.** The search answer reports its own state when it cannot run by meaning. That report is your first piece of evidence.

## The loop

1. **Search → type the sentence.** Search across everything with the sentence you wrote. Read the excerpts, not just the titles — the excerpt is where the match usually is. *Artifact: a result list with excerpts.*
2. **Read the top three excerpts.** A hit is a candidate, not a fact. For each of the top three, ask: would I have written this sentence about this item? *Artifact: three candidates judged, not three results skimmed.*
3. **Open the best candidate in full.** Read the item itself — notes and documents can be read in full; a saved link opens with its title, tags, and personal note. If it is not the right one, go back rather than guessing. *Artifact: one item opened and confirmed.*
4. **If nothing came back, change the query, not the app.** Search the same subject with a different word you would have used ("lease" instead of "rental agreement"), and search the *other* half of the memory — the person, the place, the task. *Artifact: a second, differently-worded query and its result.*
5. **If meaning search is unavailable, search by words.** Use the word-search route: quote an exact phrase you remember, filter by tag, filter by type, or browse by date. A thin result set from a degraded search is not proof that nothing exists. *Artifact: a word-based result, or a date-scoped list.*
6. **Search one source at a time when the type is the clue.** Narrow to notes, documents, bookmarks, vault files, or voice. A voice memo is findable by its transcript, not by its title. *Artifact: a source-scoped result.*
7. **Widen to the archive deliberately.** Archived items are searched and are marked as archived. If you filed something away and later forgot, look with archived material included; if you want only current work, exclude it. *Artifact: a result that includes or excludes archived material on purpose.*
8. **Confirm before you rely on it.** Open it, check it is the thing you meant, and note where it lives — collection, tag, or file path. *Artifact: a confirmed item and its location.*
9. **Fix the reason line while you are there.** If it was a saved link with no note of your own, that is why you could not find it. Open its **Edit** view and add one line in the **Notes** field now, so the next search finds it. *Artifact: one saved item that is now findable by description.*

## You end with

A query sentence you wrote · a judged candidate list · the confirmed item, opened · the source and archive scope you searched · a reason line added to one saved item that lacked one.

## Customize

- **Which sources you search** — everything by default; one source when the type of thing is your clue.
- **Archived material** — included by default, because that is where old material usually is; exclude it when you want only current work.
- **Your own agent's output** — notes an agent wrote can be left out of results when they crowd out what you wrote yourself.
- **The fallback ladder** — meaning → exact phrase → tag → type → date → source. Default: meaning first, then the ladder in order.
- **With an agent** — it tries several phrasings and reports candidates with excerpts; it does not decide which one you meant.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

You have opened the item, confirmed from its own content that it is the thing you were looking for, and can say where it lives.

## Variants

- **You know the tag but not the subject.** Filter by tag, then scan the list. Tags match whole words, so a near-miss like `ship` and `shipped` are different tags — check what the tag actually is before concluding a filter is broken.
- **It was a voice memo.** Voice transcripts are indexed and searchable by what was said, not by the title you gave it.
- **It was in an Obsidian vault.** Vault files appear in the same search, and vault-specific search narrows to them. Vault search reads the index, so it works with Obsidian closed and reflects the last sync; a file's current text comes from the Vault Browser.
- **It was a document, not a note.** Documents are a separate source. A long piece of writing you remember the shape of is usually a document.
- **Reduced route (two minutes).** One sentence, one query, open the top hit, confirm or try one alternative wording.
- **With an agent.** The agent runs three or four phrasings across the right sources and brings back candidates with excerpts for you to judge.

## If it didn't work

- **The search came back empty and meaning search was fine.** Your wording was too narrow. Search the person, the place, or the task instead of the subject; search the second half of your memory.
- **The search came back empty and meaning search was degraded.** The engine answered with word matches only. Search an exact phrase you remember, or browse by tag and date. Do not read an empty degraded result as "it does not exist".
- **You found it but it was archived.** Archived items are marked in the result. Unarchive it only if you are going to work on it; otherwise leave it filed.
- **Everything you find is something you wrote recently.** The agent's own notes can crowd out yours. Turn off including your agent's output and search again.
- **You are certain it is there but you cannot find it.** Ask someone who shares the material, or check the source you saved it from. Deleted material does not come back; archived material does.
- **The saved link has no description.** A saved link with no note of your own has little text to match. Add the reason line in its **Notes** field, then search by it.

## Do not

- Conclude "it was never saved" from an empty or degraded result.
- Trust the first title that looks close. Open it and confirm.
- Search for a filename you invented. Search what you remember.
- Save the same thing again because the search failed — now you have two copies and no memory of either.
- Let an agent declare a match on your behalf. It brings candidates; you say which one is right.

## Agent prompt

If an agent searches for you, use [prompt.md](prompt.md). It must report candidates with excerpts and the state of the search, and must never pick the answer for you.

## Evidence

See [TESTED.md](TESTED.md). This card is source-reviewed only: it has not been run on a live instance or with a participant, and it stays unpublished until the first-run cases there pass.
