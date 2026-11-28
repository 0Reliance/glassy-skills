# Design standard — Glassy Skills & Workflows

## 1. Design for a person in a situation, not a fixed user type

A card starts with a **job to be done** and the context that changes the work. Personas are useful only when they carry goals, behaviors, expectations, and constraints; demographics and labels do not make a useful route.

Use these inputs, in priority order:

1. **Desired outcome and starting material**
2. **Environment and available capabilities** — cloud/self-host, connected agent, tools, seats
3. **Experience and time available now**
4. **Solo/group context and approval boundary**
5. **Stated access, language, interaction, and presentation needs**

Do not infer a diagnosis, identity, expertise, or trust preference. Do not assign “visual learner,” “ADHD user,” or similar permanent categories. Offer multiple ways to engage, read/hear, and act while preserving the same goal. The research basis explains why.

## 2. Route with defaults, not a questionnaire

Every card has a base route: the shortest low-risk path that fulfills its promise. Variants change only when the user's context changes the outcome or required actions.

Good routing:

- **If no agent is connected**, use the base loop.
- **If an agent has write access**, offer to gather/draft; the person still makes the stated choices.
- **If several people need to act**, use the People variant after checking seats and reach.
- **If the user asks for fewer steps**, hide optional detail and keep the artifact/verification.

Bad routing:

- Asking ten profile questions before a two-minute task.
- Giving five apparently equal options with no recommendation.
- Assuming returning/expert users want the same path as a first run.
- Adding a variant merely to mention another feature.

An agent asks only when the answer changes feasibility, safety, or the selected route. Otherwise it states the chosen default and proceeds.

## 3. Keep the core card lean; disclose detail when needed

Use the Agent Skills standard for interoperable structure:

- `name`: lowercase hyphen-case, matching the folder, at most 64 characters.
- `description`: what the skill does **and when to use it**, at most 1,024 characters.
- `compatibility`: environment/tool prerequisites when needed.
- `metadata`: my status, audience/routing, ownership, and verification fields as string values.

Keep `SKILL.md` under 500 lines and focused on what is needed on every run. Put long reference material one direct link away, with the condition for reading it. Avoid nested reference chains. Use scripts for deterministic work, not for prose preferences.

The human card and agent skill share the same source. `prompt.md` carries the exact task prompt when an agent participates; it does not hide a second, different workflow.

## 4. Make selection testable

The `description` is a routing surface, not marketing copy. Include the concrete task, realistic trigger words, and a boundary when an adjacent card could be selected by mistake.

Test:

- Explicit invocation by skill name.
- Implicit invocation from a realistic goal without the name.
- A casual/noisy phrasing.
- At least one plausible near-miss that should **not** trigger.
- Different stated user contexts where the card should choose different routes.

Keep the cases that caught a real mistake. Do not optimize a description against a training set and report the same set as proof.

## 5. Calibrate freedom to risk and fragility

| Work | Instruction style |
|---|---|
| Reflection, research, design, writing | Explain the goal and constraints; allow multiple valid approaches |
| A preferred repeatable process | Give steps, parameters, and a default; allow documented variation |
| Publishing, deletion, shared/admin actions, migrations, or anything paid | Exact preconditions, a proposal/validation step, explicit approval, and read-back |

Explain why an important constraint exists. Do not use rigid commands where judgment is the safer or more useful choice.

## 6. Write a complete loop, not a tour

Every card includes:

- Promise and target situation
- Works-with and prerequisites
- Route selection with a default
- Sequential actions, one action per step
- Decision points and their consequences
- Artifacts and where to find them
- Customization
- A testable completion condition
- Recovery for predictable failures
- Privacy/control limits
- Agent prompt when applicable
- Evidence and independent review

A screen or tool name is never the artifact. “Search opened” is not a result; “the saved page was found by its reason line” is.

## 7. Accessibility is part of the base design

- Use clear labels, short blocks, simple tense, and explicit steps.
- Put guidance before the action, not only in an error message.
- Keep the user's place in the process clear.
- Do not rely on color, pointer precision, video, audio, or memory of an earlier screen as the only route.
- Offer text/transcripts for media and concise summaries for long material.
- Let the user request fewer choices, voice-first interaction, keyboard operation, or another presentation without changing the promised outcome.
- Test with the access needs claimed by the card; an able-bodied proxy run is not evidence about those needs.

## 8. Preserve agency and privacy

Ask before external publication, destructive actions, spending, overwriting someone else's work, and unrequested calendar/vault changes. Check the actual actor's permissions and the running capability manifest. Never ask a user to reveal sensitive context merely to improve a recommendation.

The agent may read only the card and context it needs. It must not receive the author's development history or our internal estate documentation by default.

## 9. Prefer evidence over comprehensiveness

Start from a real task and its corrections. Remove instructions that do not change behavior. Test against no skill or the previous version so we can tell whether the card adds value. Do not cover every edge case before the first observed run; add coverage from actual failures.
