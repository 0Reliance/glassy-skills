# Agent skills

Skills an AI agent installs so it can do a Glassy job well. Each is one folder with a `SKILL.md`.
They work with any agent that connects to Glassy; how each app connects is at
https://docs.glassy.fyi/02-core-features/integrations/mcp-server/ .

**Preview.** Drafts: written against Glassy's own tool list and not yet run end to end. A studio run
on a test Glassy checked part of `agent-review-day`; the full review has not been run. One agent followed
`make-a-board` from a request to a refreshed board on a test Glassy, with made-up notes. Each skill's
`TESTED.md` says what has and has not been run.

| Skill | Use it when |
|---|---|
| [agent-review-day](agent-review-day/SKILL.md) | The person wants their monthly look at what their agents wrote and remember |
| [make-a-board](make-a-board/SKILL.md) | The person wants a board, dashboard, countdown or map made from their notes, or a better one than they have |

## Start with the core four

Every agent that works in Glassy should have **glassy-agent**. It is the house rules: which tool
to use, where things go, how to remember, how to ask the person, what never to do. It works on
our cloud and on a Glassy you run. The other three are for a Glassy you run on your own machine.
They live in the self-host repository, beside the full guides they summarise, and change with each
release, so install them from there.

| Skill | Use it when | Works with |
|---|---|---|
| [glassy-agent](https://github.com/0Reliance/glassy-selfhost/tree/main/agents/skills/glassy-agent) | You read or write in someone's Glassy | Our cloud and a Glassy you run |
| [glassy-install](https://github.com/0Reliance/glassy-selfhost/tree/main/agents/skills/glassy-install) | Someone asks you to install Glassy on their machine | A Glassy you run |
| [glassy-setup](https://github.com/0Reliance/glassy-selfhost/tree/main/agents/skills/glassy-setup) | Glassy is installed and needs its first sign-in, your key and an AI choice | A Glassy you run |
| [glassy-troubleshoot](https://github.com/0Reliance/glassy-selfhost/tree/main/agents/skills/glassy-troubleshoot) | Glassy won't start, can't be reached, or something is missing | A Glassy you run |

Then add the skills in this folder for particular jobs, and give your agent a template's or a
workflow's `prompt.md` when you want it to set one up.

## Install a skill

Copy the skill's folder (for example `agent-review-day/`) into the place your agent reads skills
from. On Windows, `~` below means your user folder (`C:\Users\<you>`).

| Agent | Where the folder goes |
|---|---|
| Claude Code | `~/.claude/skills/`, or `.claude/skills/` inside a project |
| Codex, Copilot CLI, Gemini CLI | `~/.agents/skills/` |
| The Claude app | Add the folder as a skill in the app's settings |
| Hermes | `~/.hermes/skills/<category>/`, for example `~/.hermes/skills/productivity/` |
| Other agents | The agent's own skills folder (check its documentation) |

Each skill names the exact Glassy tools it uses, so it works the same on our cloud and on a
Glassy you run; any step that needs a Glassy you run says so and is skipped elsewhere.
