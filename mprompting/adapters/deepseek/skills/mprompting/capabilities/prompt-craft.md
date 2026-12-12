---
id: prompt-craft
role: prompt-author
when: —
after: []
reads: ["technique_plan"]
needs: [{"capability":"technique-select","label":"Technique not chosen yet","when":"The task asks the model for multi-step reasoning, a decision over examples, tool use or several chained operations, and the user has not named the prompting technique to use.","reason":"The guide gives each technique its own page with the cases it suits and where it fails; the prompt is written around the technique that page supports."}]
outputs: ["prompt_draft"]
checks: ["task_and_format_explicit", "guidance_cited", "changes_explained", "settings_stated"]
intents: [{"id":"prompt.write","description":"Write a new prompt or system message for a stated task: instruction, context, input data and output indicator, with examples, delimiters and an output format where the task needs them.","excludes":["A copy-ready task for a coding or reasoning agent to carry out on its own, with authority, verification and a completion bar","Designing the system prompt, tools and memory of an agent being built","Only choosing which prompting technique fits, with no prompt to write","Reviewing a prompt for injection, leaking, jailbreaks or bias"]},{"id":"prompt.improve","description":"Improve an existing prompt whose output is vague, off-format, inconsistent or wrong, and say what changed and which guidance each change rests on. Starts also from the complaint alone: the model ignores part of the instruction, rambles, breaks the requested format or answers differently on each run.","excludes":["Upgrading a task prompt that an agent executes on its own","A security or bias review of the prompt","Rewriting an agent's whole context and tool definitions"]},{"id":"prompt.settings","description":"Choose or explain the sampling settings of an LLM call for a use case: temperature, top_p, max length, stop sequences, frequency penalty and presence penalty. Starts also from the symptom: answers too random or too flat for the use case, words repeated over and over, or replies that run long.","excludes":["Writing or rewriting the prompt text itself"]}]
intent_checks: {"prompt.write":["task_and_format_explicit","guidance_cited"],"prompt.improve":["task_and_format_explicit","guidance_cited","changes_explained"],"prompt.settings":["settings_stated","guidance_cited"]}
tools: [{"name":"file-read","purpose":"Read the packaged guide pages and the user's existing prompt; reads only","required":true},{"name":"file-write","purpose":"Save the prompt to a file when the user asks for one; creates or replaces that file","required":false}]
hooks: []
conflicts: []
---

# Write or improve a prompt

Writes or repairs a prompt with the general method of DAIR.AI's Prompt Engineering Guide. The pages are under `<package_root>/scripts/prompt-engineering-guide/`; the paths below are relative to that folder. Open the page and section a step names: the guide's wording, examples and limits are there in full.

## Behavior

1. **Elements.** Name what the prompt holds, as `pages/introduction/elements.en.mdx` defines them: instruction, context, input data, output indicator. The page says a prompt does not need all four and the format depends on the task.
2. **Tips.** Apply `pages/introduction/tips.en.mdx`, section by section:
   - *Start Simple*: begin with a simple prompt and add elements and context as results improve; split a big task into simpler subtasks.
   - *The Instruction*: use a command ("Write", "Classify", "Summarize", "Translate", "Order"); the page reports the advice to put the instruction at the beginning and to separate it from the context with a clear separator such as `###`.
   - *Specificity*: be specific about the instruction, the outcome and the format; examples in the prompt are very effective for a specific format; details must be relevant, and prompt length is limited.
   - *Avoid Impreciseness*: prefer a specific, direct request (the page's example: "Use 2-3 sentences to explain the concept of prompt engineering to a high school student.").
   - *To do or not to do?*: say what to do instead of what not to do.
3. **Structure.** From `pages/guides/optimizing-prompts.en.mdx`, "Key Considerations for Prompt Design": structure inputs with JSON or XML, state the desired output format, use delimiters, and decompose a complex operation into subtasks.
4. **Roles.** For a chat model, `pages/introduction/basics.en.mdx` ("Prompting an LLM", "Prompt Formatting") gives the `system`, `user` and `assistant` roles and the zero-shot and few-shot formats.
5. **Models to copy from.** For a worked prompt of the same kind of task, open `pages/introduction/examples.en.mdx` (summarization, extraction, question answering, classification, conversation, code, reasoning) or the Prompt Hub: `pages/prompts/<category>/<example>.en.mdx`, each with *Background*, *Prompt*, sometimes *Prompt Template*, *Code / API* and *Reference*; `pages/prompts/_meta.en.json` and the `_meta.en.json` of each category list them.
6. **Evidence of what small changes do.** `pages/applications/workplace_casestudy.en.mdx` reports, for one classification task on `gpt-3.5-turbo`, the effect of fourteen prompt modifications (role and task instructions, repeating key points, strict templates, naming the model). Cite it as that study's result, not as a general rule.
7. **Recorded steps.** When `technique_plan` is in `recorded_outputs`, build the prompt on it: the technique's structure, with the limits its page states.
8. **Settings** (intent `prompt.settings`). From `pages/introduction/settings.en.mdx`: lower temperature for fact-based question answering, higher for creative tasks; "alter temperature or Top P but not both"; "alter the frequency or presence penalty but not both"; max length and stop sequences control length and cost. The page adds that results vary with the version of the LLM.
9. **Improving.** Read the user's prompt and its failing output first, name which tip or structure rule it misses, change only that, and list each change with its page and section.

The guide says prompt design is iterative and needs experimentation: say which parts of the draft the user should test. Image tags in a page (`<Screenshot>`, `![...]`) are figures of the site; work from the page's text.

## Output handoff

Return `prompt_draft` as a JSON string: `{"prompt": "<the full prompt text>", "elements": {"instruction": "...", "context": "...", "input_data": "...", "output_indicator": "..."}, "settings": {"temperature": null, "top_p": null, "other": "..."}, "changes": [{"change": "...", "source": "<page> > <section>"}], "sources": ["<page> > <section>"], "to_test": ["..."]}`. Leave `changes` empty for a new prompt and `settings` null where none was chosen. For a mapped step, submit it through the coordinator's `step` or `record` command with the step's `map_id` and `capability`; for a direct step, run the `record --direct` line the step carries. Read earlier outputs from `recorded_outputs`; the host never edits `<state_dir>/map.md` or `<state_dir>/state.json`.

## Checks

- **task_and_format_explicit**: the prompt states the task as an instruction and the output format, and separates instruction from input data.
- **guidance_cited**: each choice names the guide page and section it rests on.
- **changes_explained**: every change to the user's prompt is listed with the failure it addresses and its source.
- **settings_stated**: each setting proposed has a value or direction and the page's reason for it.

## Sources

Source: prompt-engineering-guide (`https://github.com/dair-ai/Prompt-Engineering-Guide`, pin `head`, commit `57673726396dd94acb23bdb1e67f27c78ee85a8e`, MIT, `LICENSE.md`).
- Selected paths used: `pages/introduction/*.en.mdx`, `pages/introduction.en.mdx`, `pages/guides/optimizing-prompts.en.mdx`, `pages/applications/workplace_casestudy.en.mdx`, `pages/prompts.en.mdx`, `pages/prompts/**` (12 category pages, 24 examples, their `_meta.en.json`).
- Mapping: the guide is a documentation site with no skill entry point; its "Introduction" section and "Prompt Hub" become the intents `prompt.write`, `prompt.improve`, `prompt.settings`.
- Source facts: `pages/introduction.en.mdx` says its examples were tested with `gpt-3.5-turbo` at `temperature=1`, `top_p=1` and that responses may vary on other models.
- Adaptation: the body orders the pages into steps; no rule, number or condition of a page was changed. Course advertising and video embeds in the pages are not carried into the steps.
- Gap: figures are not packaged (see `sources.json`, `omissions`); the pages used here hold their prompts as text.
- Relations: `technique-select` is a part of this work in some tasks (subordinate, runs first; `needs` + `reads: technique_plan`; `pages/techniques/zeroshot.en.mdx`, `fewshot.en.mdx` send the reader on from plain prompts). `prompt-risk-review` is complementary and runs after, on `prompt_draft`. `agent-context` is beside it: a prompt for one call here, the context of an agent there. `prompt-contract` (source `writing-great-prompt`) is beside it for a whole piece of work: a prompt for one LLM call here, a task an agent executes on its own there; the intents exclude each other and no output is shared.
