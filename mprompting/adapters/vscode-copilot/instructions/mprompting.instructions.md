---
applyTo: "**"
---

# Mukade system: MPrompting

MPrompting is a plugin built with Mukade. It is installed so that the work of the skills and plugins it absorbs is done with them, through these skills:

- `mprompting`: Design an agent's context, tools and component surface; Write an LLM-as-judge prompt or design and audit prompt evaluations; Audit, author or synchronize durable project instruction files (`AGENTS.md`, `CLAUDE.md`); Write a prompt contract for an agent; Write, optimize or configure a single-call prompt; Review a prompt or agent boundary for risk; Choose and apply a prompting technique

1. Before you do work one of these skills covers, invoke that skill: when the work is the request, when it comes up inside a larger task, and for each later change to it. Do not do it by hand first. Skip invocation only for a trivial, self-contained edit whose exact change the user already specified and that needs none of a skill's method, craft or coordination.
2. Work in the current checkout. Reuse its dependencies and valid build outputs, and run checks scoped to the task. If the user explicitly requests an isolated checkout, use a Git worktree. For that request, reuse the worktree already assigned to this task. If a new worktree is needed, use the host's native Git worktree tool when available, or run `git worktree add` if the host has no such tool. Use one directory in system temp only when a tool needs scratch files. When the task ends or fails, remove only the scratch files you created in that directory. The coordinator's state directory is reserved for its own metadata.
3. Tell the user about the work and its choices, not about skills, plans or steps.
4. Do not invoke a skill or plugin that MPrompting absorbs: the skills above stand in for it.
