# Tested: kid-visual-study-board (template)

## Gate decision

**Current state:** draft

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-12-24: run end to end on a self-hosted test
Glassy (Glassy 2.82.2) with a made-up 6th-grade workspace. Not yet used by a real family on live
homework.

**Blockers:** none. Note: YouTube lessons must use companion native `type="youtube"` notes because
Canvas iframes run under `sandbox="allow-scripts allow-forms"` (opaque origin).

## Studio run, 2026-12-24

- Running Glassy version: 2.82.2 (self-hosted multi-seat test instance, separate kid login).
- Verified live 15-minute sprint timer countdown, interactive 3-Thing Mission checkoff, inline SVG
  fraction bars, and tap-to-reveal worked-example cards in headless Chromium.
- Verified Spotify playlist embed renders live when `open.spotify.com` is in `CANVAS_EMBED_ORIGINS`,
  and documented native `type="youtube"` note JSON schema for zero-Shorts lesson playback.
- Privacy verified: zero cross-leakage from parent-only notes.
- Not run: a real middle schooler using the board through a full school week.

## Product claims and how each was checked

| Claim | Checked against | Result |
|---|---|---|
| Self-contained Canvas HTML board with zero external URLs | `board.html` static check and headless browser render | PASS |
| Sprint timer, mission checkoff, and reveal cards work interactively | Playwright click test on Glassy 2.82.2 | PASS |
| Native `type="youtube"` companion note renders cleanly | Glassy 2.82.2 Playwright check (`invalid_banner=0`) | PASS |
