# Agent skills

Skills an AI agent installs so it can do a Glassy job well. Each is one folder with a `SKILL.md`.
They work with any agent that connects to Glassy; how each app connects is at
https://docs.glassy.fyi/02-core-features/integrations/mcp-server/ .

**Preview.** Drafts: written against Glassy's own tool list and not yet run end to end. A studio run
on a test Glassy checked part of `agent-review-day`; the full review has not been run. Each skill's
`TESTED.md` says what has and has not been run.

| Skill | Use it when |
|---|---|
| [agent-review-day](agent-review-day/SKILL.md) | The person wants their monthly look at what their agents wrote and remember |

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
