# Research basis — skill and workflow authoring

Research performed 2026-11-27. Primary sources were preferred. These sources inform the standard; none is treated as a complete recipe by itself.

## Agent-skill authoring

| Source | What we adopted |
|---|---|
| [Anthropic — Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) | Concise context; task-specific degrees of freedom; testing across models used; specific what+when descriptions; progressive disclosure; one-level references; explicit workflows and feedback loops. |
| [Agent Skills — specification](https://agentskills.io/specification) | Interoperable `SKILL.md`; required `name`/`description`; optional `compatibility` and string-valued `metadata`; folder/name and size validation; scripts/references/assets. |
| [Agent Skills — best practices for skill creators](https://agentskills.io/skill-creation/best-practices) | Extract real tasks and corrections; inspect execution traces; coherent units; moderate detail; defaults instead of menus; procedures over declarations; gotchas; validation loops. |
| [Agent Skills — optimizing descriptions](https://agentskills.io/skill-creation/optimizing-descriptions) | Positive and near-miss negative triggering cases; realistic varied prompts; repeated evaluation and held-out cases rather than overfitting. |
| [Agent Skills — evaluating output quality](https://agentskills.io/skill-creation/evaluating-skills) | Prompt + expected output + optional files; with-skill versus no-skill/previous-version baselines; clean contexts; traces, artifacts, timing/tokens; evidence-backed assertions; pattern analysis. |
| [OpenAI — Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills) | Define outcome/process/style/efficiency success first; small targeted prompt set; deterministic behavioral checks; structured qualitative review; real failures become regression coverage. |
| [Anthropic — skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) | Capture intent and communication context; draft/evaluate/revise loop; side-by-side baseline runs; human review of outputs; avoid overfitting and prompt bloat. |
| [OpenAI — skill-creator](https://github.com/openai/skills/tree/main/skills/.system/skill-creator) | One focused job; imperative inputs/outputs; validate structure; instruction-only by default unless deterministic tooling earns its place; iterate from real use. |

## Human variability, content, and usability

| Source | What we adopted |
|---|---|
| [CAST — Universal Design for Learning](https://www.cast.org/what-we-do/universal-design-for-learning/) | There is no average brain. Set clear goals, anticipate barriers, and provide meaningful options for engagement, representation, and action/expression. |
| [CAST — UDL Guidelines 3.0 update](https://udlguidelines.cast.org/more/about-guidelines-3-0/) | Identity and context are part of variability; use asset-based, learner-centered design and address environmental/system barriers. |
| [NN/g — Personas vs. Jobs-to-Be-Done](https://www.nngroup.com/articles/personas-jobs-be-done/) | Outcomes first; useful personas add behaviors, motivations, expectations, and context—not demographics alone. New and experienced users may need different paths. |
| [NN/g — Usability Testing 101](https://www.nngroup.com/articles/usability-testing-101/) | Observe realistic tasks with target participants; iterative design needs observed use. Task success and time are useful measures. |
| [NN/g — Testing Content with Users](https://www.nngroup.com/articles/testing-content-websites/) | Match scenarios to a real participant need; test understanding, jargon, and tone rather than assuming clear writing is clear to everyone. |
| [W3C — Clear step-by-step instructions](https://www.w3.org/WAI/WCAG2/supplemental/patterns/o4p07-step-instructions/) | Clear labels, complete separated steps, guidance before/near the activity, examples, and clear errors support autonomy. |
| [W3C — Clear and understandable content](https://www.w3.org/WAI/WCAG2/supplemental/objectives/o3-clear-content/) | Common words, short sentences/blocks, literal language, clear formatting, summaries, and separated instructions. |
| [Pashler et al. — Learning Styles: Concepts and Evidence](https://pubmed.ncbi.nlm.nih.gov/26162104/) | Do not route people by supposed learning-style matching; the review found no adequate evidence base for that practice. Preferences can still guide presentation without becoming claims about learning efficacy. |

## The resulting design position

**Use JTBD for the destination, contextual personas for empathy and constraints, UDL for flexible access, Agent Skills for execution structure, and eval/usability methods for proof.**

The router does not decide who a person is. It decides which path fits the work they are doing now.
