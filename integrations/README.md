# Glassy integrations

This catalog records **source-backed Glassy support**: what connects, in which direction, on which environment, with which prerequisites and limits. It does not mean Eric has personally endorsed every service, that the connection is configured, or that a runner preset has passed a live test.

[Machine-readable catalog](catalog.json)

## Two directions that must not be confused

| Direction | Question it answers | Examples |
|---|---|---|
| **Knowledge / MCP** | Can the agent call into Glassy to find, read, remember, or write? | Claude, Codex, OpenCode, MiniMax Code, Hermes, supported editors |
| **Dispatch** | Can Glassy call into an agent to start work and record the run? | Local CLI/ACP/App Server, HTTP harnesses, hosted Agents API |

A named MCP key is an identity and permission boundary for knowledge access. It is not automatically a dispatch target. A working dispatch connection is not automatically entitled to write in Glassy.

Other directions:

- **Into Glassy:** Capture, calendar feeds, RSS/Atom, import, external content.
- **Out of Glassy:** dispatch, notifications, media playback, operator commerce events.
- **Both:** Cloud Sync, CalDAV, bidirectional vault/content workflows.
- **Local:** on-device AI, local Ollama, backup/restore, and other work that should not imply a cloud call.

## Choose an integration safely

1. **Check the running Glassy.** Read `glassy://status` over MCP, or `/api/capabilities` on the Glassy's address; cloud and self-host do not expose identical tools.
2. **Name the job.** Use an integration because a workflow needs it, not because a logo is available.
3. **Choose the actor.** Use a named key with the least scope needed. Dispatch credentials and Glassy keys are different credentials.
4. **Verify reachability from the actor that makes the call.** A browser, the Glassy container, and a hosted service have different network positions.
5. **Start with a harmless read or proposal.** Do not make the first call a delete, publish, payment, or bulk write.
6. **Read back the artifact.** Confirm the note, event, session, synced answer, or external effect—not only the connection badge.
7. **Set expiry/revocation and cleanup.** End a trial key or test connection deliberately.

## Integration families

### Capture and existing knowledge

- Glassy Capture
- Obsidian live vault and bulk import/export
- Notes and GlassyKeep import/export
- RSS/Atom feeds
- External search corpora on self-host

Useful workflows: [Capture without sorting](../skills/personal-knowledge/capture-without-sorting/SKILL.md), [Move in with your notes](../skills/personal-knowledge/move-in-with-your-notes/SKILL.md), [Knowledge gardening with the graph](../skills/personal-knowledge/knowledge-gardening-with-the-graph/SKILL.md).

### Agents

- Named MCP access for Claude, Codex, OpenCode, MiniMax Code, Hermes, OpenClaw, Gemini CLI, and supported editors
- Glassy for Claude Desktop
- Local and hosted dispatch transports

Useful workflows: [Give your agent a desk](../skills/working-with-agents/give-your-agent-a-desk/SKILL.md), [Know the limits before acting](../skills/working-with-agents/know-the-limits-before-acting/SKILL.md), [An event starts an agent](../skills/working-with-agents/event-starts-an-agent/SKILL.md).

### AI choices

- On-device browser AI
- Ollama on the owner's server
- Where voice notes get their words on a Glassy you run, and an optional Whisper server: [transcription](transcription-sidecar/README.md)
- User-supplied OpenAI, Anthropic, Gemini, MiniMax, or compatible endpoints
- Explicitly configured hosted AI for operators who sell it

The question is not “is AI included?” It is **which model, running where, paid for by whom, for this action?**

### Time, sync, and portability

- ICS feeds and CalDAV
- Cloud Sync between paired instances
- Notes, Keep, and Obsidian import/export
- Backup/restore operations for operators

Useful workflows: [Plan your week](../skills/projects-tasks/plan-your-week/SKILL.md), [Two homes, one operating picture](../skills/household-family/two-homes-one-operating-picture/SKILL.md), [Work here, answer there](../skills/working-with-agents/work-here-answer-there/SKILL.md).

### Notifications, media, and operator services

- Web Push notifications
- Media embeds and music-server playback
- Stripe commerce and webhooks for operators
- Backup and recovery operations for operators

An embed does not upload anything. A webhook does not prove a business event was applied. A backup file does not prove recovery. Each needs its own artifact check.

## What the catalog deliberately does not claim

- Browser-store availability or approval
- A working connection merely because a harness appears in the registry
- Interactive approval on transports that do not provide it
- Cloud access to People, the live vault, local subprocess dispatch, or agent image upload
- A universal full-data export from content-level import/export tools
- Support for an arbitrary third-party service not named in current Glassy source/docs

For the current entry set, read [catalog.json](catalog.json). Each entry carries its exact source path and known boundary.
