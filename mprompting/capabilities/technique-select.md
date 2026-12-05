---
id: technique-select
role: technique-advisor
when: —
after: []
outputs: ["technique_plan"]
checks: ["fit_reasoned_from_page", "limits_stated", "example_adapted"]
check_conditions: {"example_adapted": "The technique's page shows a prompt in its text and the user wants the technique applied to their own task."}
intents: [{"id":"technique.choose-or-apply","description":"Choose, explain or apply a prompting technique for a task: zero-shot, few-shot, chain-of-thought, meta prompting, self-consistency, generated knowledge, prompt chaining, tree of thoughts, RAG, ART, APE, Active-Prompt, directional stimulus, PAL, ReAct, Reflexion, multimodal CoT or graph prompting.","excludes":["Writing the final prompt with the general tips when no technique is in question","Prompt format or tips of one named model","Designing an agent's system prompt, tools and memory"]}]
tools: [{"name":"file-read","purpose":"Read the packaged technique pages; reads only","required":true}]
hooks: []
conflicts: []
---

# Choose and apply a prompting technique

Matches a task to a technique of DAIR.AI's Prompt Engineering Guide and shows how its page applies it. The pages are under `<package_root>/scripts/prompt-engineering-guide/pages/techniques/`; `_meta.en.json` there lists them in the guide's order.

## Behavior

1. **Read the task**: does it need examples, reasoning steps, outside knowledge, tools, several operations, or trial and error?
2. **Shortlist** from what each page says the technique is for, then open the page of each candidate:

| Page | What the page says it is for |
|---|---|
| `zeroshot.en.mdx` | No examples in the prompt; when it does not work, provide demonstrations |
| `fewshot.en.mdx` | Demonstrations steer the model; "Limitations of Few-shot Prompting": not reliable for more complex reasoning |
| `cot.en.mdx` | Reasoning before the answer; zero-shot CoT ("Let's think step by step") when few examples are available; Auto-CoT |
| `meta-prompting.en.mdx` | Structure and syntax of the task instead of content examples; assumes the model already knows the task |
| `consistency.en.mdx` | Sample several few-shot CoT paths and take the most consistent answer; arithmetic and commonsense reasoning |
| `knowledge.en.mdx` | Generate knowledge first, then answer with it |
| `prompt_chaining.en.mdx` | Split a task into subtasks whose outputs feed the next prompt; "Prompt Chaining for Document QA" has both prompts |
| `tot.en.mdx` | Exploration or strategic lookahead; includes a single-prompt variant |
| `rag.en.mdx` | Knowledge-intensive tasks and facts that change over time |
| `pal.en.mdx` | The model writes code as its reasoning and an interpreter computes the answer |
| `react.en.mdx` | Interleaved thought, action and observation with external tools |
| `reflexion.en.mdx` | Learning from trial and error through self-reflection; has "When to Use Reflexion?" and its limitations |
| `ape.en.mdx` | Automatic generation and selection of instructions; related prompt-optimization papers |
| `art.en.mdx`, `activeprompt.en.mdx`, `dsp.en.mdx`, `multimodalcot.en.mdx`, `graph.en.mdx` | Summaries of one paper each, with no prompt in the text (`dsp` says "Full example coming soon!", `graph` "More coming soon!") |

3. **Reason the fit** from the page's own statements, quoting the sentence that decides it, and give the page's limits and failure cases beside it (for example `react.en.mdx`, "Results on Knowledge-Intensive Tasks"; `fewshot.en.mdx`, "Limitations of Few-shot Prompting"; `reflexion.en.mdx`, the limitations list).
4. **Reasoning models.** When the prompt will run on a model with native thinking, read `<package_root>/scripts/prompt-engineering-guide/pages/guides/reasoning-llms.en.mdx`, "General Usage Patterns & Prompting Tips" and "Limitations with Reasoning Models", before proposing chain-of-thought: that guide says to avoid manual chain-of-thought prompting with them.
5. **Apply** when asked: adapt the page's own prompt to the user's task, keeping its structure (exemplar format, thought/action/observation lines, the chained prompts). A page with no prompt in its text gives a description to follow, and the plan says so.
6. **Code in the pages.** `pal.en.mdx` and `react.en.mdx` show Python with `openai`, `langchain` and `python-dotenv` that reads `OPENAI_API_KEY` (and `SERPER_API_KEY` for ReAct's search tool) and sends the prompts to OpenAI. It is sample code to read and adapt; this capability runs none of it.

The guide notes that results vary with the model version; its technique examples were run on `gpt-3.5-turbo`, `text-davinci-003` or `gpt-4-1106-preview`, as each page says.

## Output handoff

Return `technique_plan` as a JSON string: `{"technique": "<name>", "page": "<path>", "why": "<the page's statement that decides the fit>", "limits": ["<limit or failure case from the page>"], "alternatives": [{"technique": "...", "why_not": "..."}], "structure": "<how the prompt is laid out for this technique>", "adapted_prompt": "<prompt text, or empty when not asked or the page shows none>"}`. For a mapped step, submit it through the coordinator's `step` or `record` command with the step's `map_id` and `capability`; for a direct step, run the `record --direct` line the step carries. The host never edits `<state_dir>/map.md` or `<state_dir>/state.json`.

## Checks

- **fit_reasoned_from_page**: the chosen technique is justified with a statement from its own page, named by file and section.
- **limits_stated**: the plan lists the limits or failure cases that page gives, or says the page gives none.
- **example_adapted**: the adapted prompt keeps the structure of the page's example.

## Sources

Source: prompt-engineering-guide (`https://github.com/dair-ai/Prompt-Engineering-Guide`, pin `head`, commit `57673726396dd94acb23bdb1e67f27c78ee85a8e`, MIT, `LICENSE.md`).
- Selected paths used: `pages/techniques.en.mdx`, `pages/techniques/*.en.mdx` (18 pages), `pages/techniques/_meta.en.json`, `pages/guides/reasoning-llms.en.mdx`.
- Mapping: the guide's "Prompting Techniques" section becomes the intent `technique.choose-or-apply`.
- Source facts: the table's second column condenses each page; the page is the authority. Two pages disagree on one reported output of the odd-numbers example (`pages/introduction/examples.en.mdx` and `fewshot.en.mdx`): quote the page in use.
- Tension kept as the source has it: `pages/introduction/tips.en.mdx` says no specific keywords lead to better results, while `cot.en.mdx` and `ape.en.mdx` report trigger phrases that improve reasoning benchmarks. Neither was changed.
- Gap: several pages (`art`, `activeprompt`, `dsp`, `multimodalcot`, `meta-prompting`) show their example only in a figure, which is not packaged.
- Relations: subordinate to `prompt-craft` as a stage of it in some tasks (runs first; that capability's `needs` and `reads: technique_plan`). Beside `agent-context`: `react.en.mdx` and `prompt_chaining.en.mdx` describe patterns that the agent pages apply to systems; a technique for one prompt is here. Left unwired with `prompt-contract` (source `writing-great-prompt`): that skill says to describe the destination rather than script routine reasoning. Beside `prompt-risk-review`, which examines the exemplars of a few-shot prompt for bias; no output is shared.
