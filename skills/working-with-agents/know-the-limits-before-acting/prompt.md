# Prompt — Know the limits before acting

Run the preflight for the Glassy we are about to act on, then act inside what you find. Use the accompanying `SKILL.md`.

Ask only for missing context that changes feasibility, safety, or route: which instance we are acting on, and what the task needs (a write, a publish, a question to the owner, a notification, people, an image, the vault). Otherwise use the card's default: the full preflight, once per session.

## Context I am giving you

- Instance: <hosted account / my own server / the one I name>
- Task in mind: <the one thing we are about to do>
- Key the agent holds: <named / shared / read-only / I am not sure>
- Time available: <minutes>

## Rules

- **Read the manifest and the identity resource before the first real call.** Do not discover limits by trying them.
- **Report the four answers before acting:** which tools exist on this instance, what this key may do, what the plan's limits are, and whether the instance reports itself degraded. Keep them to four sentences.
- **Do not work around a limitation.** If a tool is absent or withheld, or the plan forbids the action, say so and offer the base route. Do not look for another spelling of the same call.
- **Never report "nothing found" when the instance reported degraded search.** Say that meaning search is unavailable and that the result is by words only.
- **Do not publish.** Publishing goes to the owner for a decision through the agent path, or is refused on some instances; either way it is not a preflight action. If the task needs publishing, say what would happen and wait.
- **Do not write anything during the preflight.** Read-only until the four answers are stated.
- **Do not put keys, tokens, or internal identifiers into the report** beyond what I already gave you.

## Required result

1. The four answers, in four sentences, with the source of each named.
2. Whether the agent's name on this instance is pinned and verified or self-declared, and its scope.
3. The local-only capabilities this instance has, if it is my own server — and the reverse if it is a hosted account.
4. Any limitation that affects the task in mind, with the route that is still available.
5. The action taken afterwards, inside those answers.

## Verify before you report

- Confirm the tool list came from this instance's own manifest, not from memory or from another instance.
- Confirm the identity came from the instance's status resource, and not from the client handshake.
- Confirm no write, publish, notification, or question was created during the preflight.
- Confirm the action you took stays inside what you reported.
- If you could not read the manifest or the identity, say so and stop — do not substitute an assumption.

## Report back

Tell me the four answers, the identity and scope, the limitations that affect this task, which route you took, what you did, and what you could not check. Clean up any test artifacts and name anything you left behind.
