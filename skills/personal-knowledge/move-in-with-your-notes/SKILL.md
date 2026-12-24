---
name: move-in-with-your-notes
description: Bring existing notes into Glassy — from a JSON export, loose Markdown files, a browser bookmark file, or an Obsidian vault you already use — keeping tags and dates, and recording exactly what arrived. Use when starting Glassy with an existing library, moving between Glassy instances, or deciding what to keep in Obsidian and what to work on in Glassy. Not for capturing new material and not for reorganizing what is already in Glassy.
compatibility: Glassy cloud or self-host; no agent or AI required for the base loop. Import and export live in Settings → Data and search → Import & export. Obsidian routes need the Local REST API plugin (or the Glassy Capture bridge) running against the same machine; the bulk zip route needs no live Obsidian connection.
metadata:
  status: draft
  family: personal-knowledge
  works_with: cloud,self-host
  requires: none
  capabilities: notes,documents,keep,search,import,export
  time_minutes: "45"
  risk: medium
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# Move in with your notes

## Promise

Your existing notes are in Glassy, searchable, with their tags and dates intact — and you know which ones arrived, which were skipped, and what stayed where it was.

## For

You have notes somewhere else and want them in Glassy without losing the shape they already have: tags, dates, titles, links between them. Or you have a Glassy on a new machine and want the old one back.

If you are saving new material as it happens, use **capture-without-sorting** instead. If your notes are already in Glassy and you want them tidier, use **clear-the-desk** or **knowledge-gardening-with-the-graph**.

## Works with

Cloud or self-host. **No agent and no AI is needed** for the base loop. Five sources are supported and they have different prerequisites, so the route table decides which one you use.

## Where in Glassy

Settings → Data and search → Import & export · Notes · Keep · Vault Browser · Search

## Choose your way

| If this is true now | Use this path |
|---|---|
| Your notes are in another Glassy | JSON export → import route below |
| Your notes are loose `.md` files on disk | Markdown route: zip them, then the vault-zip import |
| You have PDF or Word files (.docx) | Files route: **Documents → Add files** |
| Your links are in a browser's bookmark export | Keep import route |
| You use Obsidian and want to keep using it | Obsidian route: Glassy reads the vault, you choose what to copy |
| You want a full copy of an Obsidian vault in Glassy | Bulk zip export → import route |
| An agent may write notes | Agent route: it copies and tags; you approve what lands |

**Default:** the Obsidian route if you already use Obsidian, because it leaves your vault authoritative and copies only what you choose. Otherwise the JSON or Markdown route. Ask only for the fact that changes the route: what the source is, and whether it is your only copy.

## Before you start

1. **Name the source** and how much of it is coming: everything, one folder, or one file.
2. **Take a copy first.** Before importing anything into a Glassy that has real work in it, export what is there (**Export notes (JSON backup)**) so you can get back to it. For an Obsidian vault, **Export as Markdown vault (.zip)** is the copy.
3. **Check the prerequisite for your route.** Obsidian needs the Local REST API plugin enabled, or the Glassy Capture bridge connected, on the machine that holds the vault. The zip route needs neither — it reads a file.

## The loop

1. **Choose the route and say it out loud.** Obsidian (read the vault, copy what you choose) · JSON export/import (round-trip between Glassy instances) · Markdown files · Keep bookmark file. The rest of the loop differs only in step 3. *Artifact: one named route.*
2. **Make the copy first.** If the source is Obsidian: **Export as Markdown vault (.zip)** — all your notes as Obsidian-flavoured Markdown with YAML frontmatter. If the source is another Glassy: **Export notes (JSON backup)**. If the source is files on disk, copy the folder. *Artifact: a copy of the source that exists outside the system you are about to change.*
3. **Bring the material in.**
   - *Obsidian, whole vault:* in **Settings → Data and search → Import & export**, use **Import a Markdown vault (.zip)** with a zip of your markdown files. Glassy parses the frontmatter and recreates the notes with tags, dates, and metadata preserved.
   - *Obsidian, selected files:* open the **Vault Browser**, open a file, click **Pull to Glassy**. The file becomes a Glassy note with its frontmatter converted to note properties.
   - *Another Glassy:* use **Import a JSON backup** with the exported JSON file.
   - *Loose markdown files:* zip them and use the vault-zip import above. The help center also lists a Markdown import under Import data — if your build shows that button, use it; if it does not, the zip route and Pull to Glassy are the ones that exist.
   - *PDF and Word files:* open **Documents** and choose **Add files**, or drop the files or a whole folder on any page. A PDF opens page by page and is not changed; a .docx becomes a document you can edit, and the original is kept. Search finds the words in both. A scanned page is kept, but search knows only the file’s name. Glassy names any file it can’t take and says what to do with it.
   - *Bookmarks:* in Keep, import a Glassy Keep JSON export, a browser's HTML bookmark file, or a plain list of URLs, one per line.
   *Artifact: the notes, in Glassy, with their tags and dates.*
4. **Read the count, not the green tick.** The vault-zip import tells you how many arrived and how many could not be read; a JSON-backup import tells you how many arrived, and a rejected file stops that whole file rather than arriving half-copied. Files that could not be read are usually the ones that were too large or not text. *Artifact: a number you have actually read, and the list of failures if there were any.*
5. **Spot-check three old notes.** Open one with a tag, one with a date, and one with a link inside it. Check the tag survived, the date is right, and the link still points somewhere. *Artifact: three notes you opened and confirmed.*
6. **Find one of them by meaning, not by title.** Search for something you remember about a note — what it was about, not what it was called. This is the whole point of moving: your memory of the title was never reliable. *Artifact: one note found by description.*
7. **Write the move record.** Make a note titled "Moved in — <date>" listing the route you used, how many arrived, how many failed, and where the original copy still lives. *Artifact: the move record.*
8. **Decide what stays where.** If you use Obsidian, it remains the place your vault lives; Glassy holds an indexed view of it plus anything you deliberately copied. If you use both for editing, pick one as the source of truth per note before you start changing text in both. *Artifact: a stated source of truth per source.*

## You end with

The imported notes with tags and dates preserved · the source copy you took before touching anything · the move record (route, counts, failures, where the original lives) · three spot-checked notes · one note found by description rather than title.

## Customize

- **How much comes across** — everything, one folder, or one file. Default: one folder or one collection first, then the rest.
- **Which route** — the default is the Obsidian route if Obsidian holds your notes; otherwise JSON or Markdown.
- **What a "note" is** — short captures stay notes; long writing can become documents. Default: keep the source's own shape.
- **Bookmarks** — a browser bookmark file is imported into Keep, where collections and tags already exist. Default: import the file, then group the first ten by hand.
- **The move record** — one dated note per move, or one rolling note. Default: one dated note per move.
- **With an agent** — it copies files into Glassy and preserves frontmatter as tags; you approve what lands.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

Three old notes open with their tags and dates intact, one of them is found by describing it rather than naming it, and the move record states the route, the counts, and where the original copy still lives.

## Variants

- **You keep using Obsidian.** Obsidian stays your vault; Glassy indexes it and searches it even when Obsidian is closed, reflecting the last sync. Copy individual files into Glassy only when you want to work on them there. Glassy is not a replacement for Obsidian — it is a second place to read, search, and act on the same material.
- **Moving between two Glassy instances.** JSON round-trip through **Export notes (JSON backup)** and **Import a JSON backup**. Tags, dates, checklist items, colors, and pins are in the export; published state is not carried across, so anything you published stays private on arrival.
- **You only want links.** A browser bookmark file imports into Keep on its own, without any notes.
- **Reduced route (ten minutes).** Import one folder, spot-check three notes, write the record. Repeat per folder; do not attempt a whole vault in one sitting.
- **With an agent.** The agent pulls selected vault files or imports on your instruction, and reports counts and failures. It does not delete or overwrite anything in your source.

## If it didn't work

- **The import reports failures.** Those files were not readable as text or exceeded the per-file limit. Import them individually to see which one it is, or leave them in the source and link to them instead. A rejected file in a JSON-backup import stops that import; fix the offending file and run it again rather than assuming the rest landed.
- **Tags came across as text in the body rather than as tags.** The frontmatter was not where the source expected it. Re-tag the affected notes by hand — a small number of tags beats a script that guesses.
- **Search finds your new notes only by their exact titles.** Meaning search needs an indexing pass after a large import. Wait, then search by description; if it still fails, open the notes directly and check they are in the working space rather than archived.
- **You cannot tell whether anything was overwritten.** Imports add; they do not overwrite. Look for the count in the import result and compare it with the number of items before and after.
- **You are editing the same note in two places.** Pick one source of truth per note before you continue, or you will lose a change.

## Do not

- Import into a Glassy that already holds real work without exporting that work first.
- Treat an Obsidian copy in Glassy as the original — it is a copy, and Obsidian's file is still the source.
- Edit the same note in Obsidian and Glassy in the same session without deciding which one wins.
- Skip the failure count because the import "looked successful".
- Delete the source copy once the import looks fine. Verify first, and keep the copy until you have.

## Agent prompt

If an agent performs any part of the move, use [prompt.md](prompt.md). It must report counts and failures, must not delete or overwrite anything in your source, and must leave the move record in place.

## Evidence

See [TESTED.md](TESTED.md). This card is source-reviewed only: it has not been run on a live instance or with a participant, and it stays unpublished until the first-run cases there pass.
