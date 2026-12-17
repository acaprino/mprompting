---
id: project-instructions
role: project-instructions-author
when: —
after: []
reads: ["agent_context"]
outputs: ["project_instructions"]
checks: ["loading_and_scope_bound", "claims_verified_against_repo", "guardrails_and_transient_state_clean", "edits_synced_and_rechecked", "guidance_cited"]
intents: [{"id":"instructions.audit","description":"Audit existing AGENTS.md, CLAUDE.md or host rule files against the real repository manifests, scripts, CI and host loading rules without editing files: classify claims as VERIFIED, PARTIALLY TRUE, INCORRECT, OBSOLETE or UNVERIFIED, separate file existence from host loading and mechanical enforcement, and flag transient session state, drifting file trees, contradictory copies and bloated prose summaries over concrete guardrails. Starts also from the symptom: coding agents run outdated commands from AGENTS.md or CLAUDE.md, two instruction files disagree, or rules seem ignored.","excludes":["Editing or creating AGENTS.md or CLAUDE.md files","Writing a one-off copy-paste task contract for a single ticket","Designing runtime system prompts for an external chatbot product"]},{"id":"instructions.author-or-sync","description":"Create, update or synchronize durable repository instruction files (AGENTS.md, CLAUDE.md, host rule pointers) from verified project manifests, test commands and working guardrails, keeping always-loaded instructions concise, preserving preexisting user work and checking copy parity and reload requirements.","excludes":["Audit-only inspection where no instruction file should be written or modified","A one-off task prompt for a single feature or bugfix (`prompt-contract`)","Calibrating a plugin skill's frontmatter trigger description (`agent.component-surface`)"]}]
intent_checks: {"instructions.audit":["loading_and_scope_bound","claims_verified_against_repo","guardrails_and_transient_state_clean","guidance_cited"],"instructions.author-or-sync":["loading_and_scope_bound","claims_verified_against_repo","guardrails_and_transient_state_clean","edits_synced_and_rechecked","guidance_cited"]}
tools: [{"name":"file-read","purpose":"Read existing AGENTS.md, CLAUDE.md or host rule files, repository manifests, scripts, CI configs and custom-instructions references; reads only","required":true},{"name":"shell-exec","purpose":"Inspect repository directory layout, git status and configured commands in read-only mode when verifying claims","required":false},{"name":"file-write","purpose":"Create or update authorized AGENTS.md, CLAUDE.md or synchronized host instruction files in author-or-sync mode; never used in audit-only mode","required":false}]
hooks: []
conflicts: []
resumable: true
---

# Audit, author or synchronize durable project instruction files (`AGENTS.md`, `CLAUDE.md`)

Applies `<package_root>/custom-instructions/project-instructions/SKILL.source.md`, `instructions-auditor.md` and `references/` (`instruction-loading.md`, `working-principles.md`, `test-suite-rules.md`, `output-economy.md`, `apply-method.md`) together with the empirical coding-agent rule findings in `<package_root>/custom-instructions/prompt-engineering/references/agent-instructions.md` ("Instruction files, skills and progressive disclosure", "Coding agents").

## Behavior

**Preflight for both intents**
1. **Bind host loading and scope** (`references/instruction-loading.md`). Identify the target host(s) and configured discovery paths (root vs nested `AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`, host rules), the canonical owner file and any generated/thin-pointer synchronization rule. Distinguish three separate facts: a file exists on disk, the host configuration actually loads/imports it, and a runtime guard mechanically enforces it (a prose prohibition is not a sandbox or CI gate; keep unverified loading or enforcement claims `UNVERIFIED`).
2. **Inspect real repository sources.** Read manifests (`package.json`, `pyproject.toml`, `Cargo.toml`, etc.), entry points, configured scripts and CI workflows before judging or drafting rules. When `agent_context` is in `recorded_outputs`, align tool/workflow rules with that agent design.

**Audit durable instructions** (`instructions.audit`)
3. **Run audit-only claim and structure verification** (`instructions-auditor.md` and `prompt-engineering/references/agent-instructions.md`). Never edit repository files in `instructions.audit`:
   - Classify each concrete claim (`VERIFIED`, `PARTIALLY TRUE`, `INCORRECT`, `OBSOLETE`, `UNVERIFIED`) with its file locator and confirming or contradicting repository source. Keep unconfirmed domain intent `UNVERIFIED` rather than deleting it.
   - Check duplication, conflicting dual instruction files, broken Markdown links vs real host imports, exhaustive file trees that drift, and transient session state (task checklists, branch status, scratch paths, one-run benchmark numbers) that belongs outside durable instructions.
   - Apply the empirical coding-agent finding from `agent-instructions.md`: prioritize concrete **guardrails** (prohibitions, verified build/test commands, scope boundaries — which do not suffer the 5-output-constraint collapse) over long prose codebase summaries that raise token and step costs without improving task pass rates; note that simultaneous *output-format* obligations inside the file still count toward constraint saturation.
   - When tests exist or are planned, check policy completeness against `references/test-suite-rules.md` (commands, layers, oracle authority, isolation) without forcing templates onto projects without tests.

**Author, repair or synchronize durable instructions** (`instructions.author-or-sync`)
4. **Plan destination and derive verified content** (`project-instructions/SKILL.source.md`). If the target filename or canonical owner is ambiguous, confirm concrete destinations before writing; never maintain two independent contradictory instruction files:
   - Derive build, lint, typecheck and test commands strictly from verified repository configuration; state prerequisites and gaps honestly instead of inventing defaults.
   - Keep always-loaded instructions compact and focused on durable guardrails, linking deeper docs for on-demand reading (`references/output-economy.md`). Use `references/working-principles.md` when a new project lacks working principles and `references/test-suite-rules.md` when a test suite exists or is planned, preserving equivalent local rules already in the project.
5. **Apply, synchronize and re-verify** (`references/apply-method.md` and `instruction-loading.md`). Verify candidate files match the audited snapshot so preexisting user edits are never overwritten; edit only authorized canonical targets and regenerate/sync declared host pointer copies; recheck every path, command and copy parity; and state whether the host requires a reload or a new session for updated instructions to take effect.

## Output handoff

Return `project_instructions` as a JSON string: `{"mode": "audit | author-or-sync", "canonical_path": "...", "synced_paths": ["..."], "loading_and_enforcement": [{"target": "...", "status": "verified | unverified", "note": "..."}], "claims": [{"locator": "...", "claim": "...", "verdict": "VERIFIED | PARTIALLY TRUE | INCORRECT | OBSOLETE | UNVERIFIED", "evidence": "...", "disposition": "..."}], "transient_or_drift_items": ["..."], "draft_or_applied_summary": "...", "reload_requirement": "...", "sources": ["<path> > <section>"]}`. Submit via the coordinator's `step` or `record --direct` command; never edit `<state_dir>/map.md` or `<state_dir>/state.json`.

## Checks

- **loading_and_scope_bound**: canonical and generated instruction paths, nested scopes, host loading evidence and mechanical-vs-textual enforcement boundaries are explicitly identified (with unknowns marked `UNVERIFIED`).
- **claims_verified_against_repo**: commands, paths, dependencies, test policies and architecture statements are checked against actual repository manifests/CI and classified accurately without inventing project policy.
- **guardrails_and_transient_state_clean**: transient run state, drifting file inventories and contradictory duplicate copies are flagged or removed, favoring concrete guardrails over redundant codebase prose.
- **edits_synced_and_rechecked**: authorized edits preserve preexisting user work, update synchronized host copies from the canonical owner, re-verify paths/commands, and state session-reload requirements.
- **guidance_cited**: decisions cite the relevant `custom-instructions/project-instructions/` or `agent-instructions.md` section.

## Sources

- Source: custom-instructions — `custom-instructions/project-instructions/SKILL.md` (packaged as `SKILL.source.md`), `instructions-auditor.md`, `references/instruction-loading.md`, `references/working-principles.md`, `references/test-suite-rules.md`, `references/output-economy.md`, `references/apply-method.md`, and `custom-instructions/prompt-engineering/references/agent-instructions.md`.
- Changes for coexistence (ADR-0017): Daodan lifecycle couplings in `project-instructions/SKILL.md` and `apply-method.md` (`work-controller:work-record`, `codebase-map:map-method`, `research:science-based-approach` pointer, `<!-- LOOP-HARNESS -->` `/daodan:*` block, `docs/superpowers/` gate and `human-view.md`) are dropped because Muro's coordinator owns task state and `mprompting` is host-neutral; `apply-method.md` is mapped to `<package_root>/custom-instructions/project-instructions/references/apply-method.md`. All repository claim-audit, loading-preflight, working-principles, test-policy completeness and sync-parity rules are preserved intact.
- Relations: Reads `agent_context` when standing agent architecture or tool surfaces were designed first. Feeds `prompt-contract` (`reads: project_instructions`) so one-off coding-agent task contracts build on verified `AGENTS.md`/`CLAUDE.md` commands without duplicating durable rules. Beside `agent-context` (`agent.component-surface` authors skill/subagent descriptions, whereas `project-instructions` owns repository `AGENTS.md`/`CLAUDE.md` files).
