# Access map: the structure

One note per account, and one board that draws the chain between them. Copy the account note once
for each account and answer the prompts in place. Leave a line empty, or write "not sure", rather
than guessing: the board shows it as something to fill in later.

Never write a password, PIN, backup code, answer to a security question, ID number, or full card
or account number anywhere in it; for a reference that works like an account number, keep the
last four digits at most. Write **where** a thing is kept, never the thing itself.

---

## Part 1: one note per account

**Title:** Account: [the name you know it by]
**Tag:** `access-map`

Start with the keys: your main email, your phone, and your password manager if you use one. Most
other accounts are recovered through one of them. Use the same name every time you mention an
account, so the board can join them up: if the email's note is "Account: Main email", every other
note that is recovered through it says "Main email".

```markdown
# Account: [name]

- **What it is:** [the service, and what you use it for, in a few words]
- **A key?** yes / no
  <!-- yes for an email, your phone, a password manager, or anything other accounts are
       recovered through. The board also treats an account as a key once anything depends on it. -->
- **Recovered by:** [each way back in, separated by ";"]
  <!-- Another account on this map, by its name (e.g. "Main email; Phone: mobile"), or another way
       that is not an account (e.g. "the bank, at a branch, with ID"; "the IT desk at work").
       "not sure" if you do not know yet. -->
- **Two-step sign-in:** on / off / not sure
- **Second step comes from:** [e.g. "an authenticator app on Phone: mobile", "texts to Phone: mobile",
  "a security key"]; empty if two-step sign-in is off
  <!-- If it comes from another account or device on this map, use its name. -->
- **Backup codes are kept at:** [the place, e.g. "the paper folder in the study cupboard"], or
  "none made", or "not sure"
  <!-- The place only. Never the codes. If you keep a continuity file, you can write
       "see Where things are kept in my continuity file". -->
- **These depend on it:** [the accounts on this map that are recovered through this one, or whose
  second step comes from it]
  <!-- Your agent keeps this line in step with the other notes. By hand, update it when you add
       an account that names this one. -->
- **Who could help:** [a person who agreed to, or the provider's own help desk], or "nobody yet"
- **Last checked:** [date]

## Notes
<!-- Anything else that helps: what would stop if you lost it, a recovery email or phone that
     needs changing, a question to ask the provider. For a phone number, keep the last four
     digits at most. Never a password, code, ID number or full account number. -->
```

### How the board reads a note

| Line in the note | On the board |
|---|---|
| Recovered by | the arrows from a key to the accounts it recovers; a way that is not an account (a branch, a help desk) counts as a way back that is not lost with any account |
| Second step comes from | the arrows from a key to the accounts whose second step it holds |
| Backup codes are kept at | yes or no only: a place written down counts as a way back that needs no other account |
| Two-step sign-in, Who could help | yes or no only, for "Worth filling in" |

The board never shows where backup codes are kept, who could help, or any number.

### What the board flags under "Could lock you out"

- An account with nothing written down that recovers it, and other accounts that depend on it.
- An account recovered only by accounts that themselves have nothing written down that recovers
  them (for example: a shopping site recovered only by an old email that has no recovery).
- Accounts that recover only each other (for example: an email recovered only by a second email,
  which is recovered only by the first).
- An account whose second step comes from another account or device, with no place for backup
  codes written down and no way back outside the map.

For each key it also says what would be left with no other way back if you lost it.

---

## Part 2: the board

The board **Access map** is [board.html](board.html): one page your agent fills from the account
notes. Tag it `access-map-board` so it never appears among the account notes.

---

## With a continuity file

If you keep a [continuity file](../continuity-file/README.md), it does not need to repeat this
map. In its part 4, "Accounts and how each is recovered", keep the rows for your keys (main email,
phone, password manager, Glassy), so the person you trust has those first and the continuity
board can still see them, and replace the other rows with one line:

```markdown
The rest of my accounts, and which ones depend on which, are on my access map:
[Access map](/#/notes/[the board's id])
```

The continuity file's quarterly drill is a good time to check this map too. Its copy outside
Glassy should say that the access map exists, and print the board if you want it on paper.
