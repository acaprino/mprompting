# MPrompting router

Writing and optimizing prompts, from two absorbed sources: DAIR.AI's Prompt Engineering Guide and the `writing-great-prompt` skill. One row per capability; the host AI selects capability and intent pairs by meaning after `classification-required` returns `prompts/classify.md` and the catalog. Python validates the decision, orders declared prerequisites and manages step evidence; it never classifies a request.

| id | role | when | after | outputs | intents |
|---|---|---|---|---|---|
| prompt-craft | prompt-author | — | — | prompt_draft | prompt.write, prompt.improve, prompt.settings |
| technique-select | technique-advisor | — | — | technique_plan | technique.choose-or-apply |
| prompt-contract | agent-prompt-contract | — | — | prompt_contract | contract.new, contract.upgrade |
| agent-context | agent-context-design | — | — | agent_context | agent.workflow-or-agent, agent.context-design, agent.tool-definitions |
| prompt-risk-review | risk-review | — | — | risk_review | risk.adversarial, risk.bias-and-factuality |

## Harmonization record

Scope, set by the owner on 2026-12-05: a plugin for writing and optimizing prompts, with five jobs. Version 0.1.0 also carried notes on single models, application recipes, a lookup of research findings and lists, and twelve notebooks; the owner removed them, and the package now runs no code and reads no API key.

What each source is for:

- `prompt-engineering-guide` (`dair-ai/Prompt-Engineering-Guide`, pin `head`, commit `57673726396dd94acb23bdb1e67f27c78ee85a8e`, MIT): a documentation site that teaches prompt engineering by subject. It has no skill entry point, so the sections in scope became four on-demand capabilities that open the packaged pages by file and section: introduction, techniques, Prompt Hub, agents, risks and five single pages. The rest of the site is not selected (`sources.json`, `omissions`; `delivery.json`).
- `writing-great-prompt` (`pengqianhan/open-paper-skills`, pin `head`, commit `ece1b2946bc406353cbbab93e74be685b281b9aa`, MIT): one skill that authors a prompt contract for a coding or reasoning agent. It became `prompt-contract`, whose seven steps are the skill's seven sections and whose checks are the skill's own completion sentences.

One discovery skill, `mprompting`: five capabilities are few enough for one description, so there is no `entries.json`. Nothing is session-wide: no always-on text, no hook, no MCP server. Every output has one owner; no capability conflicts with another and none is forced with `after`.

Links across the two sources:

- `prompt-craft` and `prompt-contract`: beside, for a whole piece of work. One writes a prompt for a single LLM call; the other writes a task an agent executes on its own. Their intents exclude each other. The guide's tip that a more descriptive prompt is better and the skill's default of an equal or lower instruction count govern different artifacts; both are kept as written. Wired: exclusions only.
- `agent-context` then `prompt-contract`: complementary, in that order. `prompt-contract` reads `agent_context`, so a task prompt for an agent designed in the same job names the authority and tools that agent has. Wired: `reads`. Cost: none unless both are selected.
- `prompt-contract` then `prompt-risk-review`: complementary. The review reads `prompt_contract` when the agent will meet untrusted content. Wired: `reads`. Not a `needs`: the skill does not require a security review.
- `prompt-contract` and `technique-select`: considered and left unwired. The skill says to describe the destination rather than script routine reasoning.

Links inside the guide:

- `prompt-craft` needs `technique-select` when the task calls for reasoning, examples, tools or chained operations and no technique was named. The host judges the condition per task; `prompt-craft` reads `technique_plan`. Cost: one extra step, only when the condition holds.
- `prompt-risk-review` reads `prompt_draft` and `agent_context`. It follows either when the result is exposed to untrusted input; no capability requires it.
- `technique-select` opens `pages/guides/reasoning-llms.en.mdx` before proposing chain-of-thought for a model with native thinking. Wired as packaged material, with no step added.

No source works alone: every capability is linked to at least one other.

Disagreements inside the guide, kept as the source has them and named in the capability that meets them: specific trigger phrases (`pages/introduction/tips.en.mdx` against `pages/techniques/cot.en.mdx` and `ape.en.mdx`), chain-of-thought with reasoning models (`pages/techniques/cot.en.mdx` against `pages/guides/reasoning-llms.en.mdx`) and one reported output of the odd-numbers example.

Open points for the owner:

- Figures are not packaged. The guide's repository states no licence for the many figures it reproduces from papers with only an "Image Source" credit. Technique pages whose example is only in a figure are named in `technique-select`.
- The 17 cases of `eval-cases.json` were scored without a host: a subagent of the authoring model classified them without their expectations, and all 17 match. `trigger-eval-cases.json` and a live host session were not run.
