---
id: agent-context
role: agent-context-design
when: —
after: []
outputs: ["agent_context"]
checks: ["architecture_choice_reasoned", "context_parts_explicit", "failure_and_state_decided", "tool_definitions_complete", "component_and_trigger_calibrated", "guidance_cited"]
intents: [{"id":"agent.workflow-or-agent","description":"Decide whether a system should be built as an AI workflow (prompt chaining, routing, parallelization), an autonomous agent or a hybrid, and outline its planning, tools, memory, sub-agents and verification components.","excludes":["Writing a single prompt for one LLM call","Choosing a reasoning technique for one prompt","Writing a repository task contract for an existing coding agent","Auditing or authoring a repository's durable AGENTS.md or CLAUDE.md file"]},{"id":"agent.context-design","description":"Design or repair the standing runtime context of an agent or orchestrator: right-altitude system prompt, layered task/tool/memory context, structured I/O, per-model history scope, compaction and verified-state persistence across long jobs, sub-agent briefs/summaries and error handling. Starts also from the symptom: the agent loses track of state, repeats searches, drifts across long runs, overtriggers on escalated rules or mishandles errors.","excludes":["A prompt for a single non-agentic call","A security/injection boundary audit","Auditing durable project AGENTS.md or CLAUDE.md files against a codebase"]},{"id":"agent.tool-definitions","description":"Write, review or debug tool and function-calling definitions for an LLM or agent: consolidated tool boundaries, unambiguous names, trigger-calibrated descriptions, typed parameters, enums, response_format/pagination defaults and informative error returns. Starts also from the symptom: the agent picks the wrong tool, passes swapped or invalid arguments, overtriggers a tool on every turn or ignores an available tool.","excludes":["Deciding overall workflow-vs-agent system architecture"]},{"id":"agent.component-surface","description":"Decide whether reusable agent capability belongs in a composable skill, an isolated subagent/role or a user command, and author or calibrate skill and subagent frontmatter descriptions (`TRIGGER WHEN`, sibling-routed `DO NOT TRIGGER WHEN`, 1024-character budget, eliminating `CRITICAL: ALWAYS` emphasis escalation). Starts also from the symptom: a skill hijacks unrelated requests, fails to activate on user symptoms, or wastes a subagent context window on static reference recipes.","excludes":["Scaffolding full marketplace repositories or release pipelines","Auditing a repository's durable AGENTS.md or CLAUDE.md instructions"]}]
intent_checks: {"agent.workflow-or-agent":["architecture_choice_reasoned","guidance_cited"],"agent.context-design":["context_parts_explicit","failure_and_state_decided","guidance_cited"],"agent.tool-definitions":["tool_definitions_complete","guidance_cited"],"agent.component-surface":["component_and_trigger_calibrated","guidance_cited"]}
tools: [{"name":"file-read","purpose":"Read packaged guide pages, custom-instructions agent references and existing prompts, skills or tool schemas; reads only","required":true},{"name":"file-write","purpose":"Save a system prompt, skill/agent definition or tool schema file when requested; creates or updates that file","required":false}]
hooks: []
conflicts: []
resumable: true
---

# Design an agent's context, tools and component surface

Combines DAIR.AI's AI Agents & Context Engineering pages (`<package_root>/scripts/prompt-engineering-guide/`) with the 2026 empirical agent-instruction anatomy in `<package_root>/custom-instructions/prompt-engineering/references/agent-instructions.md` (and `prompt-engineer.md`) and the Skill-vs-Agent & Description Engineering framework in `<package_root>/custom-instructions/component-design/`.

## Behavior

**Workflow or agent** (`agent.workflow-or-agent`)
1. Open `<package_root>/scripts/prompt-engineering-guide/pages/agents/ai-workflows-vs-ai-agents.en.mdx`: choose workflow (stable requirements, predictability, explicit control, lower cost), autonomous agent (open-ended tasks, adaptive exploration) or hybrid, quoting the deciding criterion.
2. Outline components with `pages/agents/components.en.mdx` and, for multi-step orchestrators, `pages/agents/deep-agents.en.mdx` plus `<package_root>/custom-instructions/prompt-engineering/references/agent-instructions.md` ("Orchestrator briefs and worker summaries": clean subagent contexts returning condensed 1,000–2,000 token summaries).

**Standing agent context** (`agent.context-design`)
3. Apply `pages/guides/context-engineering-guide.en.mdx`, `pages/agents/context-engineering.en.mdx` and `pages/agents/context-engineering-deep-dive.en.mdx` together with `<package_root>/custom-instructions/prompt-engineering/references/agent-instructions.md` ("Four facts that frame every agent prompt", "The agent's system prompt", "By model class") and `prompt-engineer.md` ("Context Engineering", "Agentic Prompting"):
   - Write system prompts at the right altitude; avoid default few-shot demonstrations inside a tool-using agent's system prompt unless repairing a specific observed defect.
   - Structure task instructions, delimited user/external inputs, typed output schemas, dynamic runtime context (such as current date/time), and per-model history/compaction scope.
   - Express long-job persistence as **verified state** (architectural decisions, open defects, check receipts surviving compaction) rather than repetitive prose reminders; avoid `"CRITICAL: MUST"` emphasis escalation on Claude 4.5+, GPT-5+ and Gemini 3+.
   - Decide explicit error-handling and abstention behavior (for RAG/retrieved context, pair evidence-sufficiency checks with external verification per `references/empirical-notes.md`), or record why none is needed.

**Tool definitions** (`agent.tool-definitions`)
4. Apply `pages/agents/function-calling.en.mdx` (and `pages/applications/function_calling.en.mdx` as read-only API mechanics reference; execute no code) together with `<package_root>/custom-instructions/prompt-engineering/references/agent-instructions.md` ("Tool and function descriptions"):
   - Prefer fewer consolidated tools with clear namespaces over micro-tools; keep descriptions token-conscious because every call pays for them.
   - State purpose, plain trigger criteria (`"Use this tool when..."`), typed parameters with enums/constraints, pagination/truncation or `response_format` (`concise` vs `detailed`) defaults where outputs can grow large, and actionable error messages.

**Skill vs subagent & trigger descriptions** (`agent.component-surface`)
5. Open `<package_root>/custom-instructions/component-design/references/skills-vs-agents.md` and `SKILL.source.md` ("Skill vs Agent Decision", "Description Engineering") alongside `prompt-engineering/references/agent-instructions.md` ("Instruction files, skills and progressive disclosure"):
   - Choose **Skill** for reusable domain knowledge/recipes shared across agents, **Subagent/Role** only when context isolation, tool permission restriction, parallelism or a distinct worker loop is required, or **1 Skill + N specialist Agents** when both apply.
   - Write or repair frontmatter `description` fields in third person within **1,024 characters**, naming concrete user triggers and user-perceived symptoms (`TRIGGER WHEN` or host-uniform `"Use when..."`), adding `DO NOT TRIGGER WHEN` / `"Not for..."` **only** when routing a confusable case to a named sibling, never repeating terms across sentences, and removing emphasis escalation (`CRITICAL: ALWAYS invoke`).

## Output handoff

Return `agent_context` as a JSON string: `{"architecture": {"choice": "workflow | agent | hybrid | skill | subagent | skill-plus-agents", "pattern": "...", "why": "...", "components": ["..."]}, "system_prompt": "<text or empty>", "component_descriptions": [{"name": "...", "kind": "skill | subagent | command", "description": "..."}], "context_parts": {"instructions": "...", "user_input": "...", "structured_io": "...", "dynamic": "...", "memory_and_verified_state": "..."}, "error_handling": "<instructions, or reason none is needed>", "tools": [{"name": "...", "description": "...", "parameters": {}, "error_return": "..."}], "iteration": ["..."], "sources": ["<path> > <section>"]}`. Fill the fields produced by the active intent and leave others empty. Submit via the coordinator's `step` or `record --direct` command; never edit `<state_dir>/map.md` or `<state_dir>/state.json`.

## Checks

- **architecture_choice_reasoned**: workflow, agent or hybrid choice is grounded in a cited criterion of the guide and orchestrator/subagent context rules.
- **context_parts_explicit**: system role, instructions, input delimiters, structured I/O, dynamic context and compaction/verified-state handling are each written or marked not needed.
- **failure_and_state_decided**: error-handling, abstention and state-persistence behavior across turns/compaction are specified, or the handoff states why none is needed.
- **tool_definitions_complete**: every tool specifies an unambiguous name, plain trigger description, typed parameters/enums, output-size/truncation controls where relevant, and failure return behavior.
- **component_and_trigger_calibrated**: skill-vs-subagent choice follows the isolation/tool-restriction matrix, and every component `description` is third-person, <=1,024 characters, free of emphasis escalation, and scopes exclusions to named confusable neighbors.
- **guidance_cited**: each design decision cites its packaged guide page or `custom-instructions/` file and section.

## Sources

- Source: prompt-engineering-guide (`https://github.com/dair-ai/Prompt-Engineering-Guide`, pin `head`, commit `57673726396dd94acb23bdb1e67f27c78ee85a8e`, MIT) — `pages/agents.en.mdx`, `pages/agents/*.en.mdx`, `pages/guides/context-engineering-guide.en.mdx`, `pages/applications/function_calling.en.mdx`.
- Source: custom-instructions — `custom-instructions/prompt-engineering/references/agent-instructions.md`, `prompt-engineer.md`, `references/empirical-notes.md`, and `custom-instructions/component-design/SKILL.md` (packaged as `SKILL.source.md`) plus `references/skills-vs-agents.md`.
- Changes for coexistence (ADR-0017): `${CLAUDE_PLUGIN_ROOT}` paths map to `<package_root>/custom-instructions/...`. In `component-design/SKILL.md`, Daodan's `marketplace-ops:kernel-marketplace` preflight and `.claude-plugin/marketplace.json` plugin-scaffolding steps are omitted because `mprompting` authors prompts, tool definitions and component descriptions rather than marketplace release trees; its Skill-vs-Agent decision table and calibrated trigger-description rules are preserved intact in `agent.component-surface`.
- Relations: Beside `prompt-craft` (single LLM call there vs multi-turn agent/tool/component surface here). Feeds `prompt-contract` (`reads: agent_context`), `project-instructions` (`reads: agent_context`), `prompt-risk-review` (`reads: agent_context` for injection and tool-boundary exposure), and `judge-and-evals` (`reads: agent_context` for agent eval suites and `pass^k` checks).
