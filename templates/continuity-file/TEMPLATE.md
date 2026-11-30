# Continuity file: the structure

Two parts: one document you keep, and one note for the quarterly drill. Copy each part as it is and
answer the questions in place of the prompts. Leave a row empty rather than guessing: an empty
cell shows up as a gap you can fill later.

Never write a password, PIN, backup code, answer to a security question, ID number, or full card
or account number anywhere in it; for a reference that works like an account number, keep the
last four digits at most. Write where such a thing is kept, and who can help.

---

## Part 1: the document

**Title:** Continuity file
**Tag:** `continuity-file`

```markdown
# Continuity file

**Last checked:** [date of the last drill]

**Copy outside Glassy:** [where it is kept], dated [date]

**Shared in Glassy with:** nobody <!-- or: [name], to read, since [date] -->

## Read this first
If you are reading this because I cannot be reached, or because my phone, an account or my AI tool
has stopped working: this file says who to call, what is due, where things are and how my accounts
are recovered. It does not hold any passwords or codes. It is not a will and gives nobody legal
permission to act for me; it is my own notes.

### The first three things to do
<!-- The three things that matter most in the first day or two, in order.
     For example: "Call the first person under People to call." "Check What is due for anything
     in the next two weeks." "Tell my work contact I am away." -->
1.
2.
3.

## 1. People to call
<!-- In the order to call them. Ask each person before you list them, and tell them what you
     might ask of them. Write only what they agreed to. -->

| Who | What they can help with | How to reach them | Knows they are listed? |
|---|---|---|---|
| | | | yes / not yet |

## 2. What is due and when
<!-- Bills, renewals, appointments, deadlines, and anything that stops or costs more if nobody
     acts: insurance, rent or mortgage, a subscription, a domain name, a license, a tax date,
     anything living that needs looking after. "Who can step in" is a person, or "nobody yet". -->

| What | Next due | Repeats | How it is paid or done | Who can step in |
|---|---|---|---|---|
| | YYYY-MM-DD | monthly / yearly / once | | |

## 3. Where things are kept
<!-- Papers, keys, devices, the copy of this file outside Glassy, backups, and the place your
     backup codes or recovery kits are kept. Describe the place so someone you trust can find it,
     not how to open it. -->

| What | Where | Who else knows |
|---|---|---|
| | | |

## 4. Accounts and how each is recovered
<!-- If you keep an access map (the Access map template), list only your key accounts here
     (email, phone, password manager, Glassy) and link to the map for the rest. -->
<!-- Start with your email account and your phone number: most other accounts are recovered
     through them. Then your password manager, bank and money accounts (by name only), work
     accounts, your Glassy, your AI tool, and anything that renews.
     "Recovery method lives at": where the way back in is kept, e.g. "authenticator app on my
     phone; backup codes in the paper folder (see Where things are kept)".
     "Backup person": someone who can help you recover it, or who the provider lets you name.
     Never the password, the codes or the answers. -->

| Account | What depends on it | Recovery method lives at | Backup person | Notes |
|---|---|---|---|---|
| Email: | Most other accounts | | | |
| Phone number: | Sign-in texts | | | |
| Password manager: | Every saved password | | | |
| Glassy | This file, my notes and agents | | | |

## 5. If my phone, an account or my AI tool stops working

### My phone
<!-- Which sign-ins need this phone (texts, an authenticator app, a passkey), and where the
     second way in is kept. Where the phone's own backup is. -->

### My main account
<!-- Usually your email. What to do first if it is locked or lost, and which accounts to check
     after it is back. -->

### My AI tool (if you use one)
<!-- What work stops if it is off, how to do that work by hand in the meantime, and who can help
     set it up again. -->

## 6. Restoring my Glassy
<!-- Fill in the lines that apply. -->
- **Where it runs:** our cloud / a Glassy I run on [which machine, where it is]
- **How I sign in, and how that sign-in is recovered:** see the Glassy row in part 4
- **My latest export:** an export of my Glassy, made on [date], kept at [place]
- **For a Glassy I run:** where its backups are kept, how often they are made, and who set it up
  and can help. The steps to back up and restore are in the self-host guide:
  https://github.com/0Reliance/glassy-selfhost/blob/main/docs/backups.md, and moving to a new
  machine: https://github.com/0Reliance/glassy-selfhost/blob/main/docs/remove-or-move.md
- **How to tell it is back:** this file and the board "Continuity at a glance" open, and the
  drill note shows my last drill.

## 7. Reconnecting my agents (if you use one)
<!-- One row per agent. "Key name" is the name you gave its key in Glassy. -->

| Agent (key name) | Its job | Where it runs, which AI tool | What stops while it is off |
|---|---|---|---|
| | | | |

To reconnect an agent:
1. In Glassy, make a new named key for it. A key is shown once and never again, so an old key
   cannot be looked up; make a new one.
2. Give the new key to the agent's tool.
3. Turn off the old key, in Glassy where you made the key.
4. Ask the agent to read this file and the board and say what it sees.

What each agent kept in its own space is listed in Glassy where you made its key.

## 8. What I would like while I am away
<!-- Day-to-day wishes, not legal instructions: what can wait, what must not, who may collect
     post, which messages to answer and how. If you have legal papers (for example a will or a
     power of attorney), write only where they are kept. -->

## Changes since the last drill
<!-- One dated line each time you change something here between drills, so the person you trust
     can tell whether their copy is out of date. -->
```

---

## Part 2: the drill note

**Title:** Continuity drill
**Tag:** `continuity-file`

```markdown
# Continuity drill

Every three months, about twenty minutes. Check things off as you go; fix the file as you find things.
Then add a dated line to the drill log at the bottom and change "Last checked" in the file.

## People
- [ ] Each person under People to call: the way to reach them still works.
- [ ] Each of them still knows they are listed and is still willing.

## What is due
- [ ] Every date in What is due is still right; dates that have passed are moved to the next one.
- [ ] Anything new that renews, or stops if nobody acts, is added.
- [ ] Every row has someone who can step in, or says "nobody yet".

## Where things are kept
- [ ] I went and looked: each thing is where the file says.

## Accounts
- [ ] For my email account and my phone number, I found the recovery method where the file says.
- [ ] For each other account, the recovery method is still where the file says.
- [ ] Every account has a backup person, or I know which ones do not and why.
- [ ] No password, PIN, code or number has crept into the file.
- [ ] If I keep an access map: I opened it and looked at "Could lock you out".

## Glassy and agents
- [ ] I made a fresh export of my Glassy, kept it where part 6 says, and wrote the date in.
- [ ] For a Glassy I run: I saw a backup from the last week.
- [ ] Each agent in part 7 still connects and still does its job.

## The copy outside Glassy
- [ ] If anything changed today, I made a new copy and replaced the old one.
- [ ] The copy has today's date on it.

## Drill log
<!-- One line per drill: date, what you fixed, what is still a gap. -->
```

---

## Part 3: the board

The board **Continuity at a glance** is [board.html](board.html): one page your agent fills from
the file. It shows only what it needs to show a gap: account names and whether each has a recovery
method and a backup person written down, never where the recovery method is. Tag it
`continuity-file-board` so it never appears among the file's notes.
