---
name: mprompting
description: "Use when writing, optimizing or configuring a prompt, system message, structured-output or extraction prompt, or coding-agent task contract; choosing a prompting or token-efficient reasoning technique; designing agent context, tool schemas or skill/subagent trigger descriptions; writing LLM-as-judge prompts or auditing prompt/RAG eval suites; auditing or authoring durable AGENTS.md and CLAUDE.md files; or reviewing prompts and tool boundaries for injection, leaking, bias and hallucinations. Symptoms include ignored rules, broken JSON, high token burn, wrong tool calls, drifting AGENTS.md, biased judges or skipped steps. Exclude shell prompts, non-LLM code security audits and running the underlying task. MPrompting AI-routed coordinator: use it also when this work comes up inside a larger task. Never invoke a skill it absorbs: writing-great-prompt."
allowed-tools: Bash(python ${CLAUDE_PLUGIN_ROOT}/skills/mprompting/muro.py *) Bash(python "${CLAUDE_PLUGIN_ROOT}/skills/mprompting/muro.py" *) PowerShell(python ${CLAUDE_PLUGIN_ROOT}/skills/mprompting/muro.py *) PowerShell(python "${CLAUDE_PLUGIN_ROOT}/skills/mprompting/muro.py" *) Read(${CLAUDE_PLUGIN_ROOT}/**) Read(/${CLAUDE_PLUGIN_ROOT}/**)
---

# MPrompting

Work in the current checkout. Reuse its dependencies and valid build outputs, and run checks scoped to the task. If the user explicitly requests an isolated checkout, use a Git worktree. For that request, reuse the worktree already assigned to this task. If a new worktree is needed, use the host's native Git worktree tool when available, or run `git worktree add` if the host has no such tool. Use one directory in system temp only when a tool needs scratch files. When the task ends or fails, remove only the scratch files you created in that directory. The coordinator's state directory is reserved for its own metadata.

For one authorized, independent operation, choose the matching procedure.
If the whole result needs more than one procedure, use Coordinated work before starting any part.
Use it also for a proposal, a continuation of mapped work or a request to resume later.

- [Write an LLM-as-judge prompt or design and audit prompt evaluations](capabilities/judge-and-evals.md) (load saved inputs first)
- [Review a prompt or agent boundary for risk](capabilities/prompt-risk-review.md) (load saved inputs first)
- [Choose and apply a prompting technique](capabilities/technique-select.md) (save outputs for other capabilities)

Use Coordinated work for Design an agent's context, tools and component surface, Audit, author or synchronize durable project instruction files (`AGENTS.md`, `CLAUDE.md`), Write a prompt contract for an agent, Write, optimize or configure a single-call prompt.

1. For a link marked **load saved inputs first**, or to revise a result the same procedure saved before,
   call `coordinate` on `mprompting-coordinator` with action `inputs`, absolute project and
   capability ID (the filename without .md) before opening it.
   CLI: `python "${CLAUDE_PLUGIN_ROOT}/skills/mprompting/muro.py" inputs --project "<project>" --capability <id>`. Also use this check before
   changing files, sending data or saving a handoff, or if you need `<state_dir>`. For an active map,
   continue under Coordinated work.
2. Open the linked file relative to this skill. Match the intent and exclusions, follow its packaged originals,
   verify tools and hook permissions, and run the applicable intent checks. Use the launcher's folder as
   `<package_root>`. Announce a missing dependency's source and destination, install it as directed and verify it. A declined or failed installation blocks only the work that needs it.
   Keep the procedure's chosen engine.
3. Before answering, deliver the declared outputs. If the file prescribes a record, the link says to save
   outputs, or the user asked to save them, submit every output using `coordinate` (action `record`,
   `direct=true`, project, capability, outputs as payload). Each output value is a nonempty string:
   serialize a structured value to a JSON string. CLI: use one line,
   `python "${CLAUDE_PLUGIN_ROOT}/skills/mprompting/muro.py" record --project "<project>" --direct --capability <id> --outputs-json '<json>'`.
   A check you could not run belongs in the evidence. Report a failed handoff.

## Coordinated work

For dependencies, multiple operations, resumable work, an active map, or an uncertain match, use the coordinated workflow before starting.
`GUIDE.html` in the `mprompting` skill folder documents the available work.

This skill holds for the rest of the conversation. For a later request or a part of a larger task you are doing,
invoke this skill again before using it. The invocation is what lets the host run its launcher calls.
Speak to the user about the work. Run routing and record calls without announcing or recapping them.

Beyond the procedures linked above, this file holds no method. What MPrompting knows about coordinated work (the procedure, the criteria and the checks of what it
absorbs) comes back from the coordinator, with the step. Until you have a step's instructions the work is done
by hand, however small the task and however short the file: size is no reason to skip the calls. A task for one
capability takes two calls to reach its instructions (the catalog, then your decision), with no map and no
approval, and one to hand its result over.

Use the `coordinate` tool of the `mprompting-coordinator` server for the actions below. Its
arguments, with `project` the absolute project directory in every call:

- read the catalog: `{"action": "plan", "project": "<project>", "task": "<user task>"}`, with `"focus": ["<capability id>"]` to read capabilities in full
- decide: `{"action": "plan", "project": "<project>", "task": "<same task>", "payload": {<decision>}}`,
  with `"confirm": true` when the user asked for the work to be done
- hand a step over: `{"action": "step", "project": "<project>", "map_id": "<map_id>", "capability": "<step_id>",
  "payload": {"outputs": {"<name>": "<text>"}, "checks": [{"name": "<check>", "status": "pass", "evidence": "<what was run or observed>"}]}}`
- hand over the result of a `direct` answer: `{"action": "record", "project": "<project>", "direct": true,
  "capability": "<capability>", "payload": {"<name>": "<text>"}}`
- `resume` takes nothing more; `complete` takes `map_id`; `check` takes `map_id`, `capability` and the check
  objects as `payload`. The options of the launcher examples have the same names: `new`, `amend`, `brief`
  and `verify_files` are true or false, `stack` and `preserve_completed` are arrays like `focus`.

`payload` is the JSON object itself, never its text, and every output value is text. An answer
carries the arguments of the call that follows it (`submit_arguments`, and at the end
`submit_check_arguments` and `submit_complete_arguments`): send them with your values in place of the `<…>`
marks. If the server is unavailable, use the Python commands below. Pass JSON inline or via stdin. When a
file is needed for shell escaping, use a unique temporary file outside the project and remove it even on failure.

1. Read the user's task and relevant project context. Run:
   `python ${CLAUDE_PLUGIN_ROOT}/skills/mprompting/muro.py plan --compact --brief --task "<user task>" --project "<current project>"`.
2. For `classification-required`, open the returned absolute `classification_rules` path
   (older runtimes use `prompts/classify.md` beside the launcher). Reuse
   those rules when already in context. Entries marked `brief` are part of the same catalog.
   If a brief entry is relevant, include it in `--focus <ids>` alongside the areas already in focus.
   A capability in focus through a skill's name lists its tools by name; what it uses each for comes with
   its step, and before that when `--focus` names the capability itself. `needs_to_judge`, when present,
   names the capabilities whose selection carries a `needs` judgment for each prerequisite listed, also
   for one that does not apply.
   The plan covers the whole request. Interpret it by meaning. Check tools, hook permissions and prerequisites.
   Submit the decision as the plan payload, with the returned task, stack_tokens and catalog_digest.
   Reuse applicable stack options such as `--stack stack:css-only`.
   `python ${CLAUDE_PLUGIN_ROOT}/skills/mprompting/muro.py plan --task "<same task>" --project "<current project>" --classification-json <decision-json>`.
   For a `selected` decision with the work authorized, add `--confirm` to that same call.
   For `no_match` or `needs_clarification`, stop and explain the result or ask its questions.
3. Follow the active capability and run its applicable checks. Use the returned `package_root`,
   `state_dir` and `recorded_outputs`. Open the relevant sections of named packaged originals
   as needed. Reuse the brief and approvals already in the conversation.
   If `direct`, record its `required_outputs` with `direct=true` before answering.
   CLI uses `record --direct --capability <capability> --outputs-json <json>` in the same project.
   When the step needs a runtime dependency that is missing (a package, a
   command-line tool, an application), install it as the instructions say: state
   in one line what is installed, from where and to where, then check it answers
   and continue. Do not stop to ask whether to install and do not switch to
   another engine; a failed install blocks only the work that depends on it.

## Classification rules

Read `prompts/classify.md` beside the launcher for the decision. For an active map,
use the commands below to continue or refine the work.

## For coordinated or resumable work

- If `confirm` (the call had no `--confirm`), repeat with `--confirm`. Show the ordered deliverables
  and get approval first unless the result says `approval: not-needed`. Use `resume` for the same work.
- If the user wants a fresh task saved for later and there is no active map, use `--new` with its
  confirmed selection even for one step. If `active_map` is true, resume or amend the existing work;
  start a replacement only when requested.
- For a change to an active request, classify again with `--amend`. To replace an active map
  with separate work or start again after a catalog change, use `--new`.
  Preserve completed steps only when their outputs and upstream inputs still apply. Inspect the
  previous evidence before passing `--preserve-completed`. Repeat the work when validity is uncertain.
- A step can run in an isolated agent when no user input is needed. Keep user decisions in the main session.
  Pi runs all steps there. Follow `submit` for each step before starting any of its `remaining_steps`.
  Send `{"outputs": {...}, "checks": [...]}` for the bound step and its listed checks.
- Use `submit_check` for remaining checks by their `checks_by_capability` owner, then `submit_complete`.
  Record `name`, `status` and evidence. Use `pass` or `fail` from actual checks, `not-tested`
  with a reason when a check could not run, or `not-applicable` when its declared condition does not hold.
  Leave the saved map and source plugins intact. On a stale map or wrong step, report the error.
