# Changelog

## Ask your own files

- **Ask your library** is a new workflow: a question across your PDF and Word files, answered with the file and
  the page. An agent ran its search and page reading on a test Glassy.
- **Group admin kit:** a Glassy for several people is one you run. A cloud account is for one person.

## Boards made for the full view

- **make-a-board** designs for the full view first, `/#/canvas/<id>`, and hands over that address.
- **`board.py look`** takes four pictures at the room a board really gets: a laptop, a large monitor, a small
  window and a phone.
- **Three starters fit better.** The morning house keeps its greeting clear of the sun on a large monitor, the
  family week fits a laptop and fills a monitor, and the dominoes are larger on a monitor.
- **All 24 template boards use a large monitor.** Their words grow there, so a board fills the room it gets.
  Laptop and phone sizes look as before.
- **The template format** says the same for every template's board.
- **Four new templates run by an agent:** agency team pulse, contractor client pod, book and supper club night,
  and scoped AI boundary map, each with a picture on its page. The runs led to clearer words: a switch on a
  board only hides words on the screen, and the boundary map records rules but does not enforce them. The
  contractor board's wall now slides.

## PDF and Word files, and safer edits by agents — for Glassy 2.85.0 — 2026-12-24

- **Move in with your notes** has a way in for PDF and Word files.
- **An agent reads before it replaces.** The agent review day skill, the appointment card, the read-back
  helper and the template format say to send the `version` the agent read, or to use `append`.
- **The tool list** (`capabilities.json`) is read from Glassy v2.85.0.

## Boards worth opening — 2026-12-23

- **A skill for making boards.** [make-a-board](agent-skills/make-a-board/SKILL.md) takes an agent from a
  question to a finished board: read the notes, find a picture that carries the answer, build, look,
  publish, and refresh the same board later.
- **Six boards to start from,** each with example data: a morning standup, a map of your notes, a trip, a
  family week, an agent crew, and a project where one late job knocks over the next.
- **A design guide,** a button that answers a question on a Glassy you run, and words to paste.
- **A script with nothing to install.** `board.py` puts data in a board, checks it, takes pictures of it
  with the Chrome or Edge you have so the agent can see its own work, publishes it, and
  updates the same board next time.
- **Tested in part.** The boards and script ran on a test Glassy 2.84.0, and one agent followed the skill
  from a request to a refreshed board, on made-up notes. Its `TESTED.md` says what was run.

## Up to date with Glassy 2.83.0 — 2026-12-23

- **Settings paths match the new menu.** Glassy 2.83.0 splits "Connections & data" into
  **Connections** and **Data and search**, and Agent dispatch opens from **Connect your AI**. Skills
  and templates that send you to those pages now name them. Test records keep the names they saw.
- **Capability map read from Glassy 2.83.0.** Same 55 tools as 2.82.0.

## Up to date with Glassy 2.82.0 — 2026-12-19

- **Capability map read from Glassy 2.82.0.** Same 55 tools, names and descriptions as 2.81.0; only
  the version it was read from changes. 2.82.0 shows Free its five workspaces and adds an owner-only
  Admin Sales page on the cloud, neither of which is an agent tool.

## Up to date with Glassy 2.81.0 — 2026-12-17

- **Capability map read from Glassy 2.81.0.** Same 55 tools, names and descriptions as 2.80.3; only
  the version it was read from changes.
- **The map names the app release it was read from.** `capmap.py` now reads the newest `v*` tag,
  so a Glassy Desktop tag on the same commit (`desktop-v1.0.3`) no longer lands in the file.

## Up to date with Glassy 2.80.3 — 2026-12-16

- **Capability map read from Glassy 2.80.3.** Still 55 tools, the same names. Seven changed since
  the map was last read from 2.68.2: `glassy_note_create` takes checklist `items`, and the
  descriptions of `glassy_create_document`, `glassy_update_document`, `glassy_read_document`,
  `glassy_read_note`, `glassy_get_tags` and `glassy_search` were updated in the app.
- **The page is called Connect your AI.** The know-the-limits skill and the ai-provider-switch
  template sent people to "Settings → Agent access (MCP)", renamed in Glassy 2.73.0.
- **Glassy Desktop is named.** The front door says the cards work on Glassy Desktop, which is a
  Glassy on your own computer, and links it.

## Sharper examples, clear licences, and a place to report — 2026-12-06

- **Showcase boards rendered again.** The three examples on the front page are now 3200 px wide and
  set in Inter, from the same board sources, so they stay sharp on large screens. The media manifest
  records the new files.
- **A film where an agent does the upkeep.** The agent section links the 49-second Learn film of an
  assistant keeping a board up to date, with every change signed.
- **Licences GitHub can read.** `LICENSE` is now the full CC BY 4.0 text, so the repository shows its
  licence; which files are words and which are code is in `LICENSING.md`. Nothing about the terms
  changed.
- **Code of conduct, security policy and forms.** A correction form for cards that got something
  wrong, a pull request checklist, and a private address for anything that could hurt someone who
  follows a card.
- **"Tested on" explained.** The front page says that each `TESTED.md` names the Glassy version it
  was last run on, and that agents check capabilities before acting.

## Agents get the house rules — 2026-12-01

- **Start with the core four.** The agent skills page and the front door now send every agent to
  **glassy-agent** first (how to work in anyone's Glassy, on our cloud or one you run), and list
  glassy-install, glassy-setup and glassy-troubleshoot. They stay in the self-host repository,
  beside the guides they summarize, and are linked from here, not copied.
- **Agents check where they are with `glassy://status`.** Start here, the agent guide, the
  capability helper and the integrations page now read `glassy://status` first (name, which Glassy,
  limits), with `/api/capabilities` as the full manifest for agents that can make web requests.
- **agent-review-day covers every agent's memories again.** Since Glassy 2.68.0 recall says which
  agent stored each memory (`storedBy`) and `glassy_remember` can rewrite or forget the agent's own
  ones. The skill lists every agent's memories for the person, changes only its own, and hands each
  other agent its list. Still a draft; the full review has not been run.
- **Voice memos are read whole.** Five template prompts (paper trail, overwhelm triage, interview
  story bank, second opinion, first 90 days) now read a memo's full transcript with
  `glassy_read_note`, and ask the person to paste it only if that read is refused.
- **capabilities.json carries the words agents see.** `capmap.py` now fills in named values
  (`${REACH_NOTE}` became "Needs admin reach: …", `${MAX_PER_WINDOW}` became 10) and decodes
  escapes (`agentu0027s` became "agent's"). Read from Glassy v2.68.2. A repository check fails if
  a placeholder or a half-decoded escape is left.

## Listen and links — 2026-11-30

- The front door links the new Glassy Learn lesson that walks through setting up a template with your agent.
- New workflow card: **lecture to study notes**, from a lecture recorded with Listen to a study page with key points, open questions, links to your notes and a self-test. Draft, source-reviewed.
- **Meeting to movement** now starts from a Listen recording too, with the time where each decision was made.
- Glassy's own agent instructions (the MCP server's and the self-host AGENTS.md) now point agents to the templates here, from the next Glassy release.

## Content review — 2026-11-30

- The catalogs (`catalog.json`, `llms.txt`, `INDEX.md`) now list the 14 templates and the agent skill, with each one's status copied from its `TESTED.md`. A repository check fails if a `templates/` or `agent-skills/` folder is missing from them.
- The README says plainly what has been tested: the workflow cards are drafts; the 14 templates have been run by an agent on a real Glassy, and no person has yet tried one on their own data.
- Sign-up links go to `https://app.glassy.fyi/#/register`, and each template page links to the [templates page on Glassy Learn](https://learn.glassy.fyi/templates).
- Prose now uses American spelling throughout. Field names, file names, links and quoted product text are unchanged.

## Public release — 2026-11-29

- The repository is public. Words (the Markdown files: cards, templates, prompts, guides) are under CC BY 4.0, and code (the board pages, the scripts and the generated data files) is under MIT. Both are copyright Poziverse, LLC. The Glassy name, wordmark and pictures are not covered; see [assets/LICENSE.md](assets/LICENSE.md).
- 14 self-reliance templates: overwhelm triage, return path, second opinion, decision journal, paperwork inbox, paper trail, renewals watch, access map, career evidence locker, interview story bank, first 90 days, learn anything map, continuity file and AI provider switch. Each has notes, a board, a filled example with made-up data, and the prompt an agent uses to set it up.
- 4 template kits that bundle them: ready for anything, taking control of the paperwork, starting something new, and steady when overwhelmed.
- The capability map (`capabilities.json`) is read from Glassy v2.67.4. The tool claims in each template were checked against it.
- Studio run on Glassy 2.67.4: all 14 templates were run end to end by an agent on a test Glassy with made-up data. Each `TESTED.md` records the result, "AGENT RUN, PASS WITH NOTES, 2026-11-29", and what was not run. No person has yet used a template on their own data.
- Fixes from the studio run and the independent review: reviews whose choices say "change" now carry a required comment; `glassy_recall` calls in the templates now always pass a query; learn anything map names saved pages without double square brackets and re-sends an earlier note so a late link resolves; renewals watch removes its example line during set-up and shows notice periods on the board; first 90 days offers only stage dates still ahead; away briefs stay in the agent's own space until approved; write results are checked for the place they landed.
- The agent skill `agent-review-day` now reviews only the agent's own memories, because recall across all agents returns no field naming who stored a memory. Its full review has not been run; see its `TESTED.md`.
- The front door gained a "Templates for steadier days" section, an install guide for agent skills, and links to Glassy, Learn, the docs, the films, self-hosting and Glassy Capture. Internal paths and ports were removed from public records.

## Local v0.2 — 2026-11-28

- Premium user-facing front door: branded wordmark, three real board examples, outcome-based routing, starter paths, and visible evidence status.
- Added the public guide set: start, chooser, workflow anatomy, agent hand-off, evidence, examples, FAQ, and glossary.
- Added project-owned media derivatives with checksums, provenance, alt text, and public-safe processing notes.
- Added a public-surface validator and six tests, including internal-token, voice, link, alt-text, hash, and preview-boundary checks.
- All workflows remain draft and local. Public repository creation, license choice, and publication remain owner decisions.

## Local v0.1 — 2026-11-28

- Completed 39 workflow cards, 39 agent prompts, 39 evidence records, 14 universal helpers, 31 source-backed integrations, and 10 context kits.
- Added concise human and trigger-rich agent catalogs, semantic metadata checks, mandatory access/presentation routes, and 26 passing validator/catalog tests.
- Final whole-repo reconciliation and 13 live Glassy claim checks pass.
- Independent final reviewers were unavailable because of provider quota; the limitation is recorded in the [completion review](reviews/2026-11-28-completion-review.md). All workflows remain draft and local.

- Established the user-context router, dual-audience design standard, and formal evaluation process.
- Imported and corrected the first two workflows while preserving their historical test evidence.
- Built the complete mapped workflow library, universal helpers, source-backed integrations, and user-context kits.
- Added generated human/agent catalogs and executable repository checks.
- All workflow content remains local and draft until its named evidence lanes run. No public release is implied.
