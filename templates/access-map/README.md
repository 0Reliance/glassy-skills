# Access map

One note in your Glassy for each account you have, saying what recovers it, whether two-step
sign-in is on, where its backup codes are kept (the place, never the codes), what depends on it and
who could help. A board draws the chain: your keys (email, phone, password manager) at the top,
the accounts that depend on each, and the ones that could lock you out if you lost them. It never
holds a password or a code.

![The "Access map" board, filled with made-up example data](../../assets/templates/access-map.webp)

*The board, with made-up example data. [On a phone](../../assets/templates/access-map-phone.webp).*

Part of the templates on Glassy Learn: [learn.glassy.fyi/templates](https://learn.glassy.fyi/templates).

**For:** you are not sure how many accounts you have, which one is the key to the others, or which
one would lock you out of the rest if you lost it.

**You end with:**
- One note per account, **Account: <name>**, tagged `access-map`: what it is, what recovers it,
  two-step sign-in on or off, where its backup codes are kept, which other accounts depend on it,
  and who could help.
- A board, **Access map**, that shows:
  - **Could lock you out:** an account with nothing that recovers it while others depend on it;
    an account recovered only by an email that itself has no recovery; accounts that recover only
    each other; and a second step that comes from your phone with no backup codes kept anywhere.
  - **Keys, and what depends on each,** and for each key, what would be left with no other way
    back if you lost it.
  - **Worth filling in:** two-step sign-in you are not sure about, backup codes with no place
    written down, and accounts with nobody who could help.

## What is inside

| File | What it is |
|---|---|
| [TEMPLATE.md](TEMPLATE.md) | The account note, with every line and the question under it, and how the board reads it |
| [example.md](example.md) | Ten made-up accounts and the board they produce |
| [board.html](board.html) | The board: one page that draws the chain, with nothing in it until you add notes |
| [prompt.md](prompt.md) | What to give your agent so it helps you list your accounts, writes the notes with you and keeps the board current |
| [TESTED.md](TESTED.md) | What has and has not been tried |

## How it works

1. **Start with the keys.** Your main email, your phone, and your password manager if you use
   one. Most other accounts are recovered through one of these, so a map with just these three is
   already useful.
2. **List the rest.** Tell your agent what you sign in to, or ask it to look through your saved
   notes for the names of services (welcome emails you saved, receipts, renewals). It shows you the
   whole list and makes notes only for the ones you keep. It never signs in to anything.
3. **One account at a time,** answer the questions in its note. "Not sure" is a fine answer: the
   board shows it so you can find out later.
4. **Look at "Could lock you out".** Each line is a place where losing one thing could cost you
   others. What to do about it is your choice; a question for the provider can go in that
   account's note.

## With a continuity file

The access map and the [continuity file](../continuity-file/README.md) work together. The
continuity file says who to call, what is due and where things are kept; the access map holds the
full list of accounts and how they depend on each other. In the continuity file's accounts part,
keep the rows for your keys and replace the rest with a link to this board, so the same accounts
are not written in two places. The continuity file's quarterly drill has a line for checking the
map. One difference: the continuity board shows each key account's backup person by the label you
gave (for example "Friend A"); this board only shows whether someone could help. Details: [TEMPLATE.md](TEMPLATE.md#with-a-continuity-file).

## Private by default

This map is a list of the ways into your life online, so treat it as carefully as a spare key.
Everything stays in your own working space: on a Glassy with several people, nobody else sees the
notes or the board unless you share them, and the agent never shares them.

- It never holds the secrets themselves: no passwords, no PINs, no backup codes, no answers to
  security questions. For backup codes it says only **where** they are kept, and describes the
  place so you can find it, not so that the note alone opens anything.
- The board shows account names and yes or no only. It never shows where codes are kept, who could
  help, or any number.
- Name accounts the way you recognise them ("Main email", "Phone: mobile"). You do not need the
  full address or number; for a phone number, the last four digits are enough.
- Ask a person before you write them down as someone who could help.

Never put passwords, ID numbers, or full card or account numbers in it; for a reference that works
like an account number, keep the last four digits at most.

**Not advice:** This organises your own information and questions. It is not medical, legal or
financial advice, and it is not a security review: what each provider allows for recovery is up to
them. Questions for a provider go in that account's notes.

## Works with

Our cloud and a Glassy you run, the same way, for the notes, the board and the optional calendar
reminder. Nothing in it needs a Glassy you run. If you keep two Glassys in sync, set it up on one
and let sync bring it to the other.

## Without AI

1. For each account, make a new note called **Account: <name>**, paste in the account note from
   [TEMPLATE.md](TEMPLATE.md), fill in what you know and tag it `access-map`. Start with your main
   email and your phone.
2. Use the same name for an account everywhere you mention it, and when an account names another
   under "Recovered by", add it to that one's "These depend on it" line.
3. To find single points of failure by hand, read the "Recovered by" line of each note: any
   account whose only ways back are accounts with nothing on their own "Recovered by" line, and
   no backup codes kept, could lock you out.

The board is the one part that needs an agent or a pasted page.

## After a week

Your main email, your phone and your password manager (if you use one) each have a note with
"Recovered by" and "Backup codes are kept at" filled in, and the board shows at least one account
under each of them.
