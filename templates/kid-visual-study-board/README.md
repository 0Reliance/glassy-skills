# Kid visual study board

One low-reading-load visual homework board built for middle schoolers and fast-moving brains: a
working **15-minute sprint + 5-minute break timer**, **Today's 3-Thing Mission** checkoff, inline
SVG **fraction bars**, click-to-reveal **worked examples**, and safe video/music guidance with zero
streaks or nagging badges.

![The "Kid visual study board" board, filled with made-up example data](../../assets/templates/kid-visual-study-board.webp)

*The board, with made-up example data. [On a phone](../../assets/templates/kid-visual-study-board-phone.webp).*

**For:** parents, homeschoolers, and younger students who lose 45 minutes to YouTube Shorts or
staring at a wall of text when homework starts.

## What is inside

| File | What it is |
|---|---|
| [TEMPLATE.md](TEMPLATE.md) | The mission checklist, visual helper note, and safe video/music setup |
| [example.md](example.md) | A made-up 6th-grade math, space, and robotics homework launchpad |
| [board.html](board.html) | Self-contained HTML board (15-min timer, 3-Thing Mission, SVG fraction bars, reveal cards) |
| [prompt.md](prompt.md) | What to give your agent to make a kid-friendly study page without homework cheating |
| [TESTED.md](TESTED.md) | What was run on a test Glassy and what has not been run yet |

## Video & music inside Glassy (important platform note)

Glassy Canvas frames run in an isolated sandbox (`sandbox="allow-scripts allow-forms"`):
- **Spotify instrumental playlists** embed live inside Canvas once `open.spotify.com` is allowed in
  `CANVAS_EMBED_ORIGINS` (self-host).
- **YouTube nested iframes** render black inside Canvas's opaque origin (`ERR_BLOCKED_BY_ORB`).
  To give kids curated lessons with zero Shorts sidebar, place a lightweight link/card on the board
  paired with a **native `type="youtube"` Glassy note** whose `content` JSON is:
  ```json
  {"videoId":"<YOUTUBE_ID>","title":"<Title>","channelName":"<Channel>","embedSettings":{}}
  ```

## Works with

Both our cloud and a self-hosted Glassy (including Glassy for Families and free Glassy Desktop).
Works 100% with AI turned off.

## Without AI

Copy [TEMPLATE.md](TEMPLATE.md), pick just three tiny steps for this afternoon, and start one
15-minute sprint timer. Take a real 5-minute break when it hits zero.

## After a week

Starting homework took one click instead of a battle, and zero broken-streak alerts punished anyone
for taking a day off.
