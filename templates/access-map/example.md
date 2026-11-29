# Access map: a filled example

Everything below is made up to show the structure in use. The names are labels and nothing here
is a real account. Notice what is **not** in it: no password, no code, no account number, and no
full phone number. Each note says only **where** its backup codes are kept.

Ten account notes, all tagged `access-map`. Four are shown in full; the other six follow as one
line each.

---

## Account: Main email

```markdown
# Account: Main email

- **What it is:** my personal email; almost everything else sends its sign-in links here
- **A key?** yes
- **Recovered by:** Phone: mobile
- **Two-step sign-in:** on
- **Second step comes from:** an authenticator app on Phone: mobile
- **Backup codes are kept at:** the grey paper folder, study cupboard, top shelf
- **These depend on it:** Password manager; Streaming service; Cloud photos; Glassy
- **Who could help:** Friend A (named in the email's settings as a recovery contact)
- **Last checked:** 2026-11-29

## Notes
The recovery phone in its settings is the mobile, ending 0001.
```

## Account: Phone: mobile

```markdown
# Account: Phone: mobile

- **What it is:** my mobile number and the phone itself; sign-in texts and the authenticator app
- **A key?** yes
- **Recovered by:** the phone company, in a shop, with ID
- **Two-step sign-in:** not sure
- **Second step comes from:**
- **Backup codes are kept at:** none made
- **These depend on it:** Main email; Password manager; Main bank; Cloud photos
- **Who could help:** nobody yet
- **Last checked:** 2026-11-29

## Notes
Number ends 0001. Ask the phone company whether the account has a PIN for changes in the shop.
```

## Account: Old email

```markdown
# Account: Old email

- **What it is:** the email I used years ago; still receives the shopping site's messages
- **A key?** no
- **Recovered by:** not sure
- **Two-step sign-in:** off
- **Second step comes from:**
- **Backup codes are kept at:** none made
- **These depend on it:** Shopping site
- **Who could help:** nobody yet
- **Last checked:** 2026-11-29

## Notes
Question for later: move the shopping site to Main email, or add a recovery phone here.
```

## Account: Cloud photos

```markdown
# Account: Cloud photos

- **What it is:** where the phone's photos are kept
- **A key?** no
- **Recovered by:** Main email
- **Two-step sign-in:** on
- **Second step comes from:** texts to Phone: mobile
- **Backup codes are kept at:** not sure
- **These depend on it:**
- **Who could help:** nobody yet
- **Last checked:** 2026-11-29
```

## The other six, in short

| Account | A key? | Recovered by | Two-step | Second step comes from | Backup codes kept at | Who could help |
|---|---|---|---|---|---|---|
| Password manager | yes | Main email | on | Phone: mobile | recovery kit, grey paper folder | Friend A |
| Shopping site | no | Old email | off | | none made | nobody yet |
| Main bank | no | Phone: mobile; the bank, at a branch, with ID | on | Phone: mobile | none made | the bank's branch |
| Streaming service | no | Main email | off | | none made | nobody yet |
| Work email | no | the IT desk at work | on | | none made | the IT desk |
| Glassy | no | Main email | not sure | | not sure | nobody yet |

---

## The board, with these notes, on 2026-11-29

**Could lock you out (3)**
- Old email: nothing is written down that recovers it, and 1 account depends on it: Shopping site
- Shopping site: recovered only by Old email, and nothing is written down that recovers that one
- Cloud photos: the second step comes from Phone: mobile, and no place for backup codes is written down

**Keys, and what depends on each (4)**

| Key | Its own way back | If you lost it | What depends on it |
|---|---|---|---|
| Main email | Phone: mobile, backup codes (place written down) | 3 accounts with no other way back (Streaming service, Cloud photos, Glassy) | Password manager (a key too), Streaming service, Cloud photos, Glassy |
| Phone: mobile | the phone company, in a shop, with ID | 1 account with no other way back (Cloud photos) | Main email (a key too), Password manager (a key too), Main bank, Cloud photos |
| Password manager | Main email, backup codes (place written down) | every account here still has another way back | nothing yet |
| Old email | nothing written down | 1 account with no other way back (Shopping site) | Shopping site |

**Not linked to a key (1):** Work email, recovered by the IT desk at work.

**Worth filling in (8):** Phone: mobile (two-step not sure; nobody who could help), Old email,
Shopping site, Streaming service (nobody who could help), Main bank and Work email (two-step on,
no place for backup codes), Cloud photos (both), Glassy (two-step not sure; nobody who could help).

The bank is not under "Could lock you out" even though its second step comes from the phone: it
has a way back that is not an account (the branch). Losing Main email would leave three accounts
without another way back, but it is not flagged, because Main email itself has two ways back.
