---
id: prompt-contract
role: agent-prompt-contract
when: —
after: []
reads: ["agent_context", "project_instructions"]
outputs: ["prompt_contract"]
checks: ["contract_resolved", "prerequisites_grounded", "side_effects_classified", "copy_ready", "completion_evidence_bound", "pruned", "baseline_preserved"]
intents: [{"id":"contract.new","description":"Turn a task into a copy-ready prompt contract for a frontier coding or reasoning agent: a new implementation prompt, a research, experiment or visual task, a phased agent task or a reusable template, grounded in the real repository or sources, with authority, verification and a completion bar.","excludes":["A prompt for a single LLM call inside an application (instruction, context, examples, output format)","Designing the standing system prompt, tools, skill descriptions and memory of an agent being built","Auditing or authoring a repository's durable AGENTS.md or CLAUDE.md file","Only choosing a prompting technique"]},{"id":"contract.upgrade","description":"Upgrade an existing agent task prompt on evidence: keep its working behavior, remove obsolete scaffolding and duplication, add the smallest instruction that fixes a named failure, and recommend representative evals. Starts also from the symptom: an agent given the prompt skips a step, stops early, drifts out of scope or reports done without evidence.","excludes":["Fixing a prompt for a single LLM call whose output is vague or off-format","Auditing durable AGENTS.md or CLAUDE.md files against repository drift","A security review of the prompt against injection or leaking"]}]
intent_checks: {"contract.new":["contract_resolved","prerequisites_grounded","side_effects_classified","copy_ready","completion_evidence_bound","pruned"],"contract.upgrade":["contract_resolved","prerequisites_grounded","side_effects_classified","copy_ready","completion_evidence_bound","pruned","baseline_preserved"]}
tools: [{"name":"file-read","purpose":"Read the artifacts the user names, nearby repository instructions and the material the future agent will need; reads only","required":true},{"name":"shell-exec","purpose":"Discover real paths, commands and environment facts of the repository the prompt is about; read-only inspection","required":false},{"name":"web-fetch","purpose":"Retrieve current authoritative sources and official provider documentation for an externally grounded task; reads public pages","required":false},{"name":"file-write","purpose":"Save the prompt to the project-local path the user gave; creates or replaces that file","required":false}]
hooks: []
conflicts: []
resumable: true
---

# Write a prompt contract for an agent

Turns an intent into a prompt contract: a lean, copy-ready task for a frontier reasoning or coding agent that defines the destination, evidence, authority and completion bar and leaves the route to the agent. The method is `<package_root>/scripts/writing-great-prompt/SKILL.source.md`, seven numbered sections that each end with their own completion condition, with `<package_root>/scripts/writing-great-prompt/references/prompt-contract.md`. Open the section a step names.

## Behavior

Reuse `agent_context` only for this agent and task, and reuse `project_instructions` when recorded in the same project so the contract does not repeat or contradict verified durable commands and guardrails in `AGENTS.md` / `CLAUDE.md`. Carry over tool permissions, unavailable inputs and stop conditions once. Keep the executable prompt separate from its explanation.

1. **Resolve the contract** (section 1). Extract the requested artifact, user-visible outcome, explicit user values, current work layer, target environment and intended agent. Tell a one-off task from a reusable template and a new prompt from an upgrade. Inspect named artifacts and nearby repository instructions before drafting. Ask only for a missing choice that would materially change the contract; otherwise make a conservative, visible assumption.
2. **Ground the prompt** (section 2). Read the material the future agent will need. Repository tasks: discover real paths, commands, constraints, dirty-worktree risks and environment boundaries. Externally grounded tasks: retrieve current authoritative sources when access exists and label unsupported inference. Preserve the user's explicit model target; verify provider-specific capabilities before encoding them, otherwise write against generic capabilities.
3. **Set the authority envelope** (section 3). Grant safe, in-scope local actions without repeated approval. Put confirmation boundaries in one place for external writes, destructive actions, purchases, long or costly runs, protected data and material scope expansion. State the current layer (research, design, implementation, review, experiment or external coordination). Use environment gates, each with the evidence that passes it and the blocked outcome when it fails.
4. **Draft outcome-first** (section 4). Write in the language and destination the user asked: directly copyable, addressed to the future agent, imperative, with no commentary on how the prompt was produced. Use only sections that change behavior; the section lists the usual ones for complex agent tasks. Describe the destination rather than scripting routine reasoning or tool calls. For complex implementation, tool-using, research-grounded, visual, phased or cross-provider prompts, read the reference before completing the draft: "Contract Anatomy", the rule of "Decision Rules" for the task's kind, "Cross-Provider Portability", "Completion Patterns".
5. **Bind completion to evidence** (section 5). Give each required result a checkable criterion: targeted tests for changed behavior, build, type and lint checks, a smoke test when full validation is expensive, rendered inspection for visual artifacts. Require actual commands and results, with passed, failed and unrun checks told apart. Define `complete`, `incomplete` and `blocked`.
6. **Prune** (section 6). Run the contradiction and no-op audit sentence by sentence with the section's six rules. Default to equal or lower instruction count. For an upgrade: preserve working behavior, remove one class of scaffolding at a time, and recommend representative evals rather than claiming the rewrite is better by inspection (reference, "Upgrade and Evaluation Loop").
7. **Deliver** (section 7). Save to the requested project-local path when one is given; otherwise return the prompt in one copyable Markdown block or artifact. Keep provider-specific wrappers outside the portable core unless the user targets one runtime. Report the path, intended use, assumptions and validation performed. Before delivery answer every question of the reference's "Final Audit".

When `agent_context` is in `recorded_outputs`, the authority and the tools the prompt names are the ones that agent has. When `project_instructions` is in `recorded_outputs`, reference the verified project commands and guardrails rather than duplicating durable policy into the one-off task prompt.

## Output handoff

Return `prompt_contract` as a JSON string: `{"prompt": "<the full copy-ready prompt>", "kind": "new | upgrade | template", "saved_path": "<path or null>", "intended_agent": "...", "work_layer": "...", "assumptions": ["..."], "unresolved": ["..."], "validation": ["<what was checked and how>"], "evals_recommended": ["..."]}`. Submit via the coordinator's `step` or `record --direct` command; never edit `<state_dir>/map.md` or `<state_dir>/state.json`.

## Checks

- **contract_resolved**: outcome, authorized scope, available evidence and the meaning of completion are known or explicitly marked unresolved.
- **prerequisites_grounded**: every named prerequisite was read, or the prompt states how the future agent must handle its absence.
- **side_effects_classified**: every likely side effect is authorized, gated or outside scope.
- **copy_ready**: the prompt can be pasted into the intended agent without surrounding explanation or unresolved placeholders, unless the user asked for a template.
- **completion_evidence_bound**: every user-visible deliverable has evidence that can prove it exists and works.
- **pruned**: every remaining sentence changes behavior, resolves ambiguity, protects evidence or defines completion.
- **baseline_preserved**: the upgrade keeps the current outcome, explicit values, safety constraints and output schema, names the failure each added instruction addresses, and claims no improvement that evals do not support.

## Sources

- Source: writing-great-prompt (`https://github.com/pengqianhan/open-paper-skills`, pin `head`, commit `ece1b2946bc406353cbbab93e74be685b281b9aa`, MIT) — `skills/writing-great-prompt/SKILL.md` (packaged as `SKILL.source.md`), `skills/writing-great-prompt/references/prompt-contract.md`.
- Adaptation: none to what the skill prescribes; reading `agent_context` and `project_instructions` are package handoffs so one-off task contracts align with standing agent tools and verified repository `AGENTS.md`/`CLAUDE.md` rules.
- Relations: Beside `prompt-craft` (single LLM call there vs autonomous agent task here) and beside `project-instructions` (one-task contract here vs durable repository `AGENTS.md`/`CLAUDE.md` there; `reads: project_instructions` when durable rules were audited or authored first). Complementary after `agent-context` (`reads: agent_context`). Followed optionally by `prompt-risk-review` (`reads: prompt_contract`) for untrusted inputs and by `judge-and-evals` (`reads: prompt_contract`) for task-completion evaluation suites. Left unwired with `technique-select`.
