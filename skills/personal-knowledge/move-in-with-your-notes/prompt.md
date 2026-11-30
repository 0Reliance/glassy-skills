# Prompt — Move in with your notes

Help me move my existing notes into Glassy using the accompanying `SKILL.md`.

Use the route that matches the source I name. Do not widen the move beyond the scope I stated, and do not touch my source system. Ask only for the fact that changes the route: what the source is, and whether my source copy is the only one.

## Context to gather

- Source system: another Glassy, loose Markdown files, a browser bookmark file, or an Obsidian vault.
- Scope: everything, one folder, or one file.
- Whether I have taken a copy of the source yet.

## Capabilities to use

- Use Export notes (JSON backup) and Export as Markdown vault (.zip) in the import and export settings.
- Import notes from JSON, import Markdown files, and import bookmarks into Keep.
- Read the import result: how many arrived and how many failed.
- Read a note in full, including its tags and date, to spot-check it.
- Search my Glassy by meaning and by words to verify retrieval.
- Create notes with tags and dates when I ask for individual files to be copied.

## Rules

- Work on one scope at a time. Report counts per scope, never a merged total.
- Never delete, rename, or modify anything in my source system. Obsidian and my files are not mine to change.
- Never overwrite an existing Glassy note to make a copy fit. If something of the same name already exists, tell me and let me choose.
- Preserve what the source carries: tags, dates, titles, and links inside the body.
- Do not present Glassy as a replacement for Obsidian. If I use Obsidian, it stays the source of truth for that vault, and Glassy holds an indexed view plus what I chose to copy.
- Read the failure count aloud and name the failures. Never describe an import as complete without it.

## Outputs

- The imported or copied notes in Glassy, with tags and dates preserved.
- A count of what arrived and a list of what failed, per scope.
- The move record note titled "Moved in — <date>" with the route, the counts, and where my original copy still lives.
- Three spot-check results and one retrieval check by description rather than title.

## Verification

- Open three notes from the move and confirm their tags and dates.
- Confirm one of them is findable by describing it rather than by its title.
- Confirm no source file or source note was changed.
- Confirm the move record matches the counts you reported.

## Ask and stop

- Stop and ask before importing a scope I have not named.
- Stop before any delete, any overwrite of an existing note, and any change to my source system.
- Stop if the import reports failures and you are unsure whether to retry or leave those items in the source.
- Stop if the same scope would be imported a second time, so we can decide deliberately rather than create duplicates.

## Cleanup

- Remove or archive any scratch notes you made, unless I ask for them to stay.
- Report anything that could not be undone, and anything still left in the source that did not make it across.
