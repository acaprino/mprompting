# MPrompting router

Writing, optimizing, evaluating and governing prompts and agent instructions from two pinned upstream sources (`dair-ai/Prompt-Engineering-Guide`, `writing-great-prompt`) harmonized with the owner's `custom-instructions/` collection (2026 model-class gate, behavioral-contract & variant-frontier optimizer, structured-output ladder, extraction & judge shapes, causal AI-boundary audit, eval-suite validity, durable `AGENTS.md`/`CLAUDE.md` audit, and skill/subagent trigger engineering). Upon `classification-required`, the runtime returns `prompts/classify.md` and the catalog; the host AI selects explicit capability/intent pairs with reasons (or `no_match` / `needs_clarification`), while Python validates binding, prerequisites and step evidence without heuristic classification.

| id | role | when | after | outputs | intents |
|---|---|---|---|---|---|
| prompt-craft | prompt-author | — | — | prompt_draft | prompt.write, prompt.improve, prompt.settings |
| technique-select | technique-advisor | — | — | technique_plan | technique.choose-or-apply |
| prompt-contract | agent-prompt-contract | — | — | prompt_contract | contract.new, contract.upgrade |
| agent-context | agent-context-design | — | — | agent_context | agent.workflow-or-agent, agent.context-design, agent.tool-definitions, agent.component-surface |
| prompt-risk-review | risk-review | — | — | risk_review | risk.adversarial, risk.bias-and-factuality |
| judge-and-evals | eval-and-judge-design | — | — | eval_plan | eval.judge-prompt, eval.suite-design-or-audit |
| project-instructions | project-instructions-author | — | — | project_instructions | instructions.audit, instructions.author-or-sync |

## Harmonization record

Sources and roles:

- `prompt-engineering-guide` (`dair-ai/Prompt-Engineering-Guide`, pin `head`, commit `57673726396dd94acb23bdb1e67f27c78ee85a8e`, MIT): foundational elements, 18 prompting techniques, Prompt Hub templates, agent/workflow concepts and risk basics across `prompt-craft`, `technique-select`, `agent-context` and `prompt-risk-review`.
- `writing-great-prompt` (`pengqianhan/open-paper-skills`, pin `head`, commit `ece1b2946bc406353cbbab93e74be685b281b9aa`, MIT): seven-section repository-grounded task contracts for coding/reasoning agents (`prompt-contract`).
- `custom-instructions` (22 owner Markdown files, digest `4c2bdf1ef9f2`, MIT provenance from the owner's legacy Daodan suite): adds the 4-tier 2026 model-class gate, behavioral contract, 3-pole variant frontier, semantic diff, epistemic labels, structured-output enforcement ladder and extraction prompting to `prompt-craft`; 14 reasoning and token-efficient patterns to `technique-select`; empirical tool/context rules and skill-vs-subagent trigger calibration (`agent.component-surface`) to `agent-context`; causal untrusted-authority tracing (`ai-boundary-auditor`) and RAG abstention limits to `prompt-risk-review`; plus two new capabilities: `judge-and-evals` (`judge-prompting.md` + `ai-evaluation-auditor.md`) and `project-instructions` (durable `AGENTS.md`/`CLAUDE.md` audit and authoring).

One discovery skill, `mprompting` (no `entries.json`, no always-on policy, no hooks, no MCP servers, no API keys). Every output has one owner.

Links across sources and capabilities:

- `technique-select` → `prompt-craft`: conditional prerequisite (`needs` + `reads: technique_plan`) when multi-step or token-efficient reasoning/chaining is needed and unnamed (+1 step when applicable).
- `agent-context` → `prompt-contract` and `project-instructions`: complementary (`reads: agent_context`); standing tools and architecture inform task contracts and durable `AGENTS.md`/`CLAUDE.md` rules.
- `project-instructions` → `prompt-contract`: complementary (`reads: project_instructions`) so one-off task contracts reuse verified repo commands rather than duplicating durable rules.
- `prompt-craft`, `agent-context`, `prompt-contract` → `prompt-risk-review`: complementary (`reads: prompt_draft, agent_context, prompt_contract`) when untrusted input, tool sinks or exemplar bias are reviewed.
- `prompt-craft`, `agent-context`, `prompt-contract` → `judge-and-evals`: complementary (`reads: prompt_draft, prompt_contract, agent_context`) to turn `Predicted` prompt changes into paired evals or isolated LLM-as-judge rubrics.
- `prompt-craft`, `prompt-contract`, and `project-instructions` stand beside one another by artifact: single LLM call (`prompt-craft`), one-off autonomous task (`prompt-contract`), durable repository rule files (`project-instructions`).

Coexistence resolutions (ADR-0017):

- Model-era tensions between DAIR.AI (`gpt-3.5-turbo` / `text-davinci-003`) and 2026 vendor rules (`model-guidance.md`) are resolved via explicit model-class branches rather than averaging.
- Legacy monorepo couplings (`${CLAUDE_PLUGIN_ROOT}`, `/prompt-optimize` slash dispatch, `work-controller`, `LOOP-HARNESS`, `marketplace-ops` repo scaffolding, external non-LLM security taxonomies) are mapped to `<package_root>/custom-instructions/...` or omitted in favor of Muro's coordinator (`delivery.json`).
