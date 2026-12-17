---
id: technique-select
role: technique-advisor
when: —
after: []
outputs: ["technique_plan"]
checks: ["model_class_checked", "fit_reasoned_from_source", "limits_and_cost_stated", "example_adapted"]
check_conditions: {"example_adapted": "The chosen technique's source page or reference provides a prompt structure and the user wants the technique applied to their task."}
intents: [{"id":"technique.choose-or-apply","description":"Choose, compare, explain or apply a prompting or reasoning technique for a task, gated by model class and token cost: zero-shot, few-shot, chain-of-thought, Step-Back, Plan-and-Solve, Least-to-Most, Self-Ask, Skeleton-of-Thought, meta prompting, self-consistency, generated knowledge, prompt chaining, tree of thoughts, RAG, ART, APE, Active-Prompt, directional stimulus, PAL, ReAct, Reflexion, multimodal CoT, graph prompting, or token-efficient reasoning patterns (Chain of Draft, Concise CoT, TALE token-budget prompting, Sketch-of-Thought). Starts also from the symptom: reasoning tokens cost too much on easy inputs, or adding step-by-step examples hurt a reasoning or small local model.","excludes":["Writing a general prompt when no reasoning, exemplar or decomposition technique is in question","Authoring an autonomous coding agent's repository task contract","Designing an agent's standing system prompt, tool schemas or AGENTS.md files"]}]
tools: [{"name":"file-read","purpose":"Read the packaged technique pages and reasoning-patterns references; reads only","required":true}]
hooks: []
conflicts: []
---

# Choose and apply a prompting technique

Matches a task and target model class to a prompting or token-efficient reasoning pattern from DAIR.AI's Prompt Engineering Guide (`<package_root>/scripts/prompt-engineering-guide/pages/techniques/` and `pages/guides/reasoning-llms.en.mdx`) and `<package_root>/custom-instructions/prompt-engineering/references/reasoning-patterns.md` (with `SKILL.source.md` and `references/empirical-notes.md`).

## Behavior

1. **Gate by model class first.** Open `<package_root>/custom-instructions/prompt-engineering/SKILL.source.md` ("The model-class gate") and `references/reasoning-patterns.md` ("Reasoning models change the defaults"):
   - *When targeting a frontier reasoning model* → also check `<package_root>/scripts/prompt-engineering-guide/pages/guides/reasoning-llms.en.mdx`: default to **no explicit reasoning scaffold** (direct goal + success criteria + native `effort` / `reasoning_effort` / `thinking_level`; never worked reasoning traces as few-shot exemplars; brief plan only at lowest effort).
   - *When targeting a hybrid open reasoner* → switch thinking via mode tokens or thinking prefill, zero-shot first, and consult training-free routing options in `reasoning-patterns.md`.
   - *When targeting a small open-weight instruct model (<30B)* → test zero-shot first (CoT can gain or lose heavily by model/task), keep input/output exemplars short with pinned delimiters, and sweep shot counts (`references/empirical-notes.md`).
   - *When targeting an older non-reasoning model* → apply the classic scaffold catalog where multi-step math, logic, decomposition or tool use warrants it.
2. **Shortlist across both catalogs** and open the matching file/section:
   - **DAIR.AI technique pages** (`<package_root>/scripts/prompt-engineering-guide/pages/techniques/`): `zeroshot.en.mdx`, `fewshot.en.mdx`, `cot.en.mdx`, `meta-prompting.en.mdx`, `consistency.en.mdx`, `knowledge.en.mdx`, `prompt_chaining.en.mdx`, `tot.en.mdx`, `rag.en.mdx`, `pal.en.mdx`, `react.en.mdx`, `reflexion.en.mdx`, `ape.en.mdx`, plus paper-summary pages (`art.en.mdx`, `activeprompt.en.mdx`, `dsp.en.mdx`, `multimodalcot.en.mdx`, `graph.en.mdx` — note where examples in those five pages existed only in unpackaged figures).
   - **Extended & token-efficient patterns** (`<package_root>/custom-instructions/prompt-engineering/references/reasoning-patterns.md`): Selection cheat sheet, *Step-Back Prompting*, *Plan-and-Solve*, *Least-to-Most*, *Self-Ask*, *Skeleton-of-Thought*, and the **token-efficiency pole** (*Chain of Draft*, *Concise CoT*, *Token-budget prompting / TALE*, *Sketch-of-Thought*), plus "Cost-aware selection" and "Combinations".
3. **Reason the fit, cost and failure modes.** Quote or cite the deciding criteria from the opened page/section, state latency and output-token multiplication (for example Self-Consistency and Tree-of-Thought multiply calls/tokens, whereas Chain of Draft or native `effort` cuts reasoning verbosity), and present the efficiency vs accuracy trade-off rather than picking the efficiency pole silently.
4. **Adapt when requested.** Adapt the chosen pattern's structure to the user's task while respecting the model-class rules. Sample Python in `pal.en.mdx` or `react.en.mdx` (`OPENAI_API_KEY`, `SERPER_API_KEY`) is reference material only; execute none of it.

## Output handoff

Return `technique_plan` as a JSON string: `{"model_class": "...", "technique": "<name, or none-native-reasoning>", "source": "<file > section>", "why": "<statement deciding the fit>", "token_cost_profile": "...", "limits": ["<limit or failure case>"], "alternatives": [{"technique": "...", "why_not": "..."}], "structure": "<prompt layout for this technique>", "adapted_prompt": "<prompt text, or empty when not asked or source has no prompt text>"}`. Submit via the coordinator's `step` or `record --direct` command; never edit `<state_dir>/map.md` or `<state_dir>/state.json`.

## Checks

- **model_class_checked**: the recommendation accounts for the target model class (including avoiding redundant manual CoT or worked reasoning exemplars on native reasoning models).
- **fit_reasoned_from_source**: the chosen pattern (or decision to use none) is justified from its specific guide page or `reasoning-patterns.md` section.
- **limits_and_cost_stated**: failure modes, shot/delimiter caveats and call or output-token costs from the source are explicitly stated.
- **example_adapted**: the adapted prompt preserves the chosen technique's structure and model-class constraints.

## Sources

- Source: prompt-engineering-guide (`https://github.com/dair-ai/Prompt-Engineering-Guide`, pin `head`, commit `57673726396dd94acb23bdb1e67f27c78ee85a8e`, MIT) — `pages/techniques.en.mdx`, `pages/techniques/*.en.mdx` (18 pages), `pages/guides/reasoning-llms.en.mdx`.
- Source: custom-instructions — `custom-instructions/prompt-engineering/references/reasoning-patterns.md`, `SKILL.md` (packaged as `SKILL.source.md`), and `references/empirical-notes.md`.
- Changes for coexistence (ADR-0017): `${CLAUDE_PLUGIN_ROOT}/skills/prompt-engineering` paths map to `<package_root>/custom-instructions/prompt-engineering`. Where DAIR.AI's figure-omitted pages (`meta-prompting`, `art`, `activeprompt`, `dsp`, `multimodalcot`) lack inline prompt text, the capability states that omission as before while supplying full worked structures for the 14 reasoning and token-efficient patterns in `reasoning-patterns.md`.
- Relations: Subordinate stage to `prompt-craft` when reasoning, exemplar calibration or chaining is needed and unnamed (`prompt-craft` declares `needs` and `reads: technique_plan`; +1 step when applicable). Beside `agent-context` (single-prompt ReAct/chaining pattern here vs multi-component agent architecture there). Left unwired with `prompt-contract`, which specifies outcomes rather than scripting reasoning scaffolds.
