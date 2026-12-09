---
id: agent-context
role: agent-context-design
when: —
after: []
outputs: ["agent_context"]
checks: ["architecture_choice_reasoned", "context_parts_explicit", "failure_behaviour_decided", "tool_definitions_complete", "guidance_cited"]
intents: [{"id":"agent.workflow-or-agent","description":"Decide whether a task is built as an AI workflow (prompt chaining, routing, parallelization) or as an autonomous agent, or a hybrid, and outline its components: planning, tools, memory, sub-agents, verification.","excludes":["Writing a single prompt for one LLM call","Choosing a prompting technique for one prompt","Writing the task prompt that an existing coding or reasoning agent will execute"]},{"id":"agent.context-design","description":"Design or repair the context of an agent: system prompt, task instructions, structured inputs and outputs, dynamic elements such as the date, memory and state, sub-agent messages, error handling, and the loop of observing runs and refining. Starts also from the symptom: the agent loses track of the task, forgets earlier state, mishandles errors or deviates from run to run.","excludes":["A prompt for a single non-agentic call","A security review of the agent against prompt injection"]},{"id":"agent.tool-definitions","description":"Write, review or debug tool definitions and function calling for an LLM or agent: names, descriptions, parameters and enums, the action and observation loop, intermediate steps, and the API call that passes tools. Starts also from the symptom: the agent picks the wrong tool, passes wrong arguments or does not call a tool it has.","excludes":["Deciding the overall architecture of the system"]}]
intent_checks: {"agent.workflow-or-agent":["architecture_choice_reasoned","guidance_cited"],"agent.context-design":["context_parts_explicit","failure_behaviour_decided","guidance_cited"],"agent.tool-definitions":["tool_definitions_complete","guidance_cited"]}
tools: [{"name":"file-read","purpose":"Read the packaged agent and context engineering pages and the user's existing prompts or tool definitions; reads only","required":true},{"name":"file-write","purpose":"Save a system prompt or tool definitions to a file when the user asks; creates or replaces that file","required":false}]
hooks: []
conflicts: []
resumable: true
---

# Design an agent's context and tools

Applies the "AI Agents" section and the context engineering guide of DAIR.AI's Prompt Engineering Guide. Pages are under `<package_root>/scripts/prompt-engineering-guide/`; paths below are relative to it. Open the page and section each step names.

## Behavior

**Workflow or agent** (`agent.workflow-or-agent`)
1. Read `pages/agents/ai-workflows-vs-ai-agents.en.mdx`. "What Are Agentic Systems?" and "Choosing Between Workflows and Agents" give the two lists: workflows when requirements are clear and stable, predictability is essential, explicit control, debugging and cost matter; agents when tasks are open-ended, flexibility matters more than predictability, the problem space is complex. "Hybrid Approaches" covers combining them.
2. Pick the pattern from "Common AI Workflow Patterns" (prompt chaining, routing, parallelization) or the agent form, and quote the list item that decides it.
3. Outline components with `pages/agents/components.en.mdx` (planning, tools, short- and long-term memory) and, for long multi-step work, `pages/agents/deep-agents.en.mdx` (planning, orchestrator and sub-agents, context retrieval, context engineering, verification). Carry the best-practice lists of the first page ("For AI Workflows", "For AI Agents").

**Context** (`agent.context-design`)
4. Follow `pages/guides/context-engineering-guide.en.mdx`, "Context Engineering in Action", part by part: *System Prompt*, *Instructions*, *User Input* (delimiters), *Structured Inputs and Outputs* (required fields, types, scales, an output example), *Tools* (the current date and time as context), *RAG & Memory*, *States & Historical Context*.
5. Apply `pages/agents/context-engineering.en.mdx`: "Context Engineering Best Practices" (eliminate ambiguity, make expectations explicit, implement observability, iterate on behaviour, balance flexibility and constraints), "Layered Context Architecture" (system, task, tool, memory layers), "Context Validation" (completeness, clarity, consistency, testability) and "Common Context Engineering Pitfalls" (over-constraint, under-specification, ignoring error cases), with its good and bad prompt examples.
6. For a worked system prompt, use `pages/agents/context-engineering-deep-dive.en.mdx`: "System Prompt Engineering", "Tool Definitions and Usage Instructions" (state allowed status values; flexible instructions while developing and testing, rigid ones in production when consistency and completeness are critical), "Sub-Agent Communication", "Context Length Management", "Error Handling in System Prompts".
7. Decide the failure behaviour. The pages say error-handling instructions help "in some cases": write them, or record why the agent needs none.
8. Give the loop the pages prescribe: deploy, observe, identify deviations, refine, test, repeat; and the metrics of "Measuring Context Engineering Success".

**Tools** (`agent.tool-definitions`)
9. Follow `pages/agents/function-calling.en.mdx`: "The Role of Tool Definitions" (name, description, parameters), "Best Practices for Tool Definitions" (specific descriptions that say when to use the tool, usage context repeated in the system prompt, enums and examples for parameters, informative error messages), "The Agent Loop: Actions and Observations", "Debugging Function Calls" (which tools were called, arguments, observations, token usage). The page notes that tool definitions are sent on every call and cost tokens: concise but descriptive.
10. For the API mechanics (the `tools` array, reading `tool_calls`, passing the result back), use `pages/applications/function_calling.en.mdx`. Its code targets the OpenAI API with `gpt-3.5-turbo-1106` and reads `OPENAI_API_KEY`; it is sample code to read and adapt, and this capability runs none of it.

The agent pages use n8n and named models (Gemini 2.5 Pro and Flash, GPT-4.1-mini, GPT-5) as their example; `context-engineering-guide.en.mdx` says "the tool doesn't matter". Keep the user's own stack.

## Output handoff

Return `agent_context` as a JSON string: `{"architecture": {"choice": "workflow | agent | hybrid", "pattern": "...", "why": "<list item from the page>", "components": ["..."]}, "system_prompt": "<text or empty>", "context_parts": {"instructions": "...", "user_input": "...", "structured_io": "...", "dynamic": "...", "memory_state": "..."}, "error_handling": "<instructions, or the reason none is needed>", "tools": [{"name": "...", "description": "...", "parameters": {}}], "iteration": ["..."], "sources": ["<page> > <section>"]}`. Fill the parts the chosen intent produced and leave the others empty. For a mapped step, submit it through the coordinator's `step` or `record` command with the step's `map_id` and `capability`; for a direct step, run the `record --direct` line the step carries. The host never edits `<state_dir>/map.md` or `<state_dir>/state.json`.

## Checks

- **architecture_choice_reasoned**: the choice between workflow, agent and hybrid rests on a named item of the page's lists.
- **context_parts_explicit**: role, task instructions, input delimiting, output structure with field types and allowed values, and dynamic context are each written or marked not needed.
- **failure_behaviour_decided**: the context holds error-handling instructions, or the handoff says why none is needed.
- **tool_definitions_complete**: every tool has a name, a description that says when to use it, typed parameters with constraints, and what it returns on failure.
- **guidance_cited**: each decision names its page and section.

## Sources

Source: prompt-engineering-guide (`https://github.com/dair-ai/Prompt-Engineering-Guide`, pin `head`, commit `57673726396dd94acb23bdb1e67f27c78ee85a8e`, MIT, `LICENSE.md`).
- Selected paths used: `pages/agents.en.mdx`, `pages/agents/*.en.mdx` (7 pages), `pages/agents/_meta.en.json`, `pages/guides/context-engineering-guide.en.mdx`, `pages/applications/function_calling.en.mdx`.
- Mapping: the guide's "AI Agents" section and its context engineering guide become three intents; `pages/agents/introduction.en.mdx` is background for all three.
- Source facts: the three context engineering pages overlap. The guide page builds one planner sub-agent's prompt part by part; `context-engineering.en.mdx` gives principles and pitfalls from a deep research agent; the deep dive gives that agent's full system prompt and its multi-agent redesign. `function-calling.en.mdx` (agents) teaches tool definitions and debugging; `function_calling.en.mdx` (applications) teaches the OpenAI request and response.
- Adaptation: step 7 turns the pages' "in some cases" into a recorded decision instead of a mandatory section; nothing else was reworded into a rule. Course advertising in the pages is not carried.
- Gap: the workflow diagrams of these pages are figures and are not packaged; the pages describe each one in text.
- Relations: beside `prompt-craft` (one call there, a system here). Complementary to `prompt-contract` (source `writing-great-prompt`), which runs after and reads `agent_context` when a task prompt is written for the agent designed here: the standing context here, one task there. Complementary to `prompt-risk-review`, which runs after on `agent_context` (`deep-agents.en.mdx`, "Verification", names prompt injection among what agents still suffer from). Beside `technique-select`: prompt chaining and ReAct as techniques there, as system patterns here.
