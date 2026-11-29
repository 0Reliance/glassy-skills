---
name: reusable-asset-shelf
description: Keep the assets you reuse — images, templates, boilerplate, layouts — on one shelf, each with a manifest recording where it came from, who it may go to, and a checksum so you can tell a changed file from the one you approved. Use when you are about to make the same piece again and want the right starting point.
compatibility: Glassy cloud or self-host; no agent or AI required. A checksum tool on your own machine is optional — the manifest works without one, with a weaker fingerprint.
metadata:
  status: draft
  family: content-publishing
  works_with: cloud,self-host
  requires: none
  capabilities: notes,documents,search
  time_minutes: "40"
  risk: low
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---

# Reusable asset shelf

**Promise** — "The files and blocks I reuse sit in one place, each with a record of where it came from and whether it has changed since I approved it."

**For** — You make pieces that keep needing the same things: the same cover image, the same opening paragraph, the same layout, the same diagram. You are copying them from old work and neither you nor anyone else can say which copy is current or what is allowed to go out. If you are making one piece now and need a starting point, use [idea to draft](../idea-to-draft/SKILL.md).

**Works with** — our cloud, your machine, or your own server. **No agent or AI is needed.** A checksum is optional: where you have a hashing tool on your own machine, the manifest records a hash; where you do not, it records a weaker fingerprint and says so. The manifest lives in a document; the assets stay wherever they already live.

**Where in Glassy** — Documents · Notes · Search · your own files on disk

## Choose your way

| If this is true now | Use this path |
|---|---|
| You have three or four assets you reuse | Base loop below |
| You have a large pile and no idea what is current | Triage route: list candidates first, promote only what has been used twice |
| An agent may read and write | Agent route: it writes the manifest rows and checksums; you decide what goes on the shelf |
| Assets live on your own machine | Manifest-only route: record paths and hashes without moving anything |
| Assets live in Glassy | Link route: the manifest points at the note, document or image |
| The assets include someone's face, voice, or screen | Privacy route: a privacy class per asset, and a redaction step before any use |
| A stated access need changes the presentation | Same outcome; a text index instead of thumbnails, and descriptions in place of previews |
| The shelf is for other people to use | Shared route, on a self-hosted instance where the group exists and permissions are deliberate |

**Default:** the base loop. Ask only for missing information that changes which path is safe.

## Before you start

1. **A candidate list.** Write down the assets you have reused. Assets used once are not a shelf yet.
2. **Where each asset lives.** In Glassy, on your own disk, or both. The manifest records the location; it does not move the file.
3. **A checksum tool**, if you have one on your own machine. Optional. Without one you record a weaker fingerprint and label it.
4. **Who may see the shelf.** Default: you. Shared shelves need deliberate permissions.

## The loop

1. **List the candidates.** Every asset you have reached for more than once: images, templates, boilerplate paragraphs, layouts, diagrams, code, audio. *Artifact: one list.*
2. **Move one in.** Put it where you will find it: a folder on your disk, a collection in Glassy, or a note that holds the template text. One place, not two. *Artifact: one asset in its home.*
3. **Write its manifest row.** One row per asset, in a document you keep:
   - **Name** — what it is and what it is for, in one line.
   - **Location** — the exact path, or the note, document or image it lives in.
   - **Provenance** — where it came from, who made it, and whether you have the right to reuse it. Include the source URL or the person.
   - **Permission class** — who may see it: only you, your household or group, or the open web.
   - **Checksum** — the hash of the file's bytes, or, where you have no hashing tool, a fingerprint you can still compare: size in bytes and the date of last change. Label which one you recorded.
   - **Last verified** — when you last confirmed the file on disk is the one your row describes.
   *Artifact: one row, six fields, no blanks.*
4. **Compare the checksum against the file.** Re-run the hash, or re-check size and date, and verify it matches the row. A row you have never compared is a wish, not a record. *Artifact: one compared row.*
5. **Mark the assets that were changed.** If a checksum no longer matches, the file changed since you approved it. Re-look at it, then update the row and its verified date. *Artifact: one updated row.*
6. **Record the plan separately from the asset.** An asset you intend to make but have not made belongs in a short "to make" list with its own description — not on the shelf. A shelf holds files that exist. *Artifact: a "to make" list.*
7. **Redact what cannot travel.** An asset showing a face, a voice, a name, a screen with someone else's messages, or a client document is redacted or replaced before it goes on the shelf, and the row says what was changed. *Artifact: one redacted asset, one noted redaction.*
8. **Write the shelf index.** A short list of what is on the shelf and what each one is for, so you can find it without opening the manifest. *Artifact: one index.*
9. **Use one asset in a real piece, then check it back.** Make the thing, then verify the asset you used is the one the row describes — same bytes, same permission class. *Artifact: one used-and-checked asset.*

## You end with

One candidate list · one asset in one home · one manifest row per asset with name, location, provenance, permission class, checksum and last-verified date · one compared row · one updated row · a separate "to make" list · one redacted asset with the redaction noted · one shelf index · one used-and-checked asset.

## Customize

- **The checksum** — default: a hash of the file's bytes. Without a hashing tool, size in bytes plus the last-change date, labelled as the weaker check. Never leave it blank.
- **Where the manifest lives** — default: one document, one row per asset, in a table you can scan. A note per asset is fine if the count is small.
- **Permission classes** — default: three — yours only, yours plus a named group, open web. Add more only if a real case needs it.
- **What counts as an asset** — default: things used twice or more. A one-off belongs in the piece, not the shelf.
- **How long a row stays** — default: keep the row after the asset is retired, with the location marked retired. A missing row is indistinguishable from a lost file.
- **Access and presentation** — default: text descriptions that work without thumbnails, and a text index rather than a visual wall. Ask for a list instead of a table, fewer fields, or a read-aloud summary of each row.
- **Access / presentation:** state any current typing, reading, vision, hearing, motor, attention, or language needs. Offer plain text, shorter chunks, fewer choices, or a non-visual/non-speaking alternative where relevant; keep the same artifact and check it with the person using it.

## Done when

Every asset on the shelf has a row with all six fields, the checksum of each file matches the one you recorded when you last compared it, and nothing on the shelf shows a person or a document that has not been cleared for it.

## Variants

- **With an agent** — it writes the rows, computes the checksums, and compares them. It does not promote an asset to the shelf, and it does not decide a permission class.
- **Triage of a large pile** — promote only what has been used twice. The rest stays a list. A shelf of thirty things you have used once is an inbox.
- **Assets that live in Glassy** — the manifest points at the note, document or image; the shelf is the manifest plus the collection.
- **Assets that live on your machine** — the manifest records the path and the hash, and stays in Glassy so it is findable wherever the files are.
- **A shared shelf** — on a self-hosted instance with people, share with read permission by default. Editing rights are deliberate.
- **A shelf with someone else's material** — third-party images and fonts carry their own terms. The provenance row records them; permission class records what you may do.

## If it didn't work

- **What the user sees:** two versions of the same asset, and no way to say which one a piece used.
- **What to do:** the checksum is the tiebreaker, not your memory. Compare both against their rows; the one that matches the current file is the live copy, and the other is a candidate for the trash.
- **A checksum stopped matching after you edited the file.** That is the check working. Re-look at the file, decide whether the change is an improvement, then update the row and the verified date.
- **The manifest is full of assets you have never used.** Promote nothing until it has been used twice. Delete the candidates that have not earned a row.
- **An asset shows a face or someone's screen.** Take it off the shelf, redact it or replace it, and note the change in the row. A shelf is not a private corner; it is copied from.
- **A row has no checksum.** The row is decoration. Compute a hash, or record size and date and label it, before you trust that asset again.

## Do not

- Put an asset on the shelf before it exists. Plans go on a separate list.
- Copy an asset into two homes. One home, one row.
- Leave a permission class blank. Blank means unknown, and unknown does not travel.
- Assume a checksum still matches because nothing felt different.
- Keep someone's face, voice, name or client document on a shelf without clearing it and saying so in the row.
- Let a row outlive the file without marking it retired.

## Agent prompt

If an agent writes manifest rows, computes checksums, or promotes an asset for you, use [prompt.md](prompt.md). It must never promote an asset on its own, must never invent a provenance or a permission class, and must redaction-check anything that shows a person.

## Evidence

See [TESTED.md](TESTED.md). Source-reviewed against the current product documentation and a live instance's capability manifest; no run has been performed. This card stays a draft until a shelf holds one asset whose checksum is compared against the file and whose permission class is written down.
