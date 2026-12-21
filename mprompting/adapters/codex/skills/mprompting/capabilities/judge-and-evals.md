---
id: judge-and-evals
role: eval-and-judge-design
when: —
after: []
reads: ["prompt_draft", "prompt_contract", "agent_context"]
outputs: ["eval_plan"]
checks: ["judge_shape_calibrated", "agreement_and_bias_guarded", "grader_ladder_and_cases_defined", "leakage_and_validity_audited", "guidance_cited"]
intents: [{"id":"eval.judge-prompt","description":"Write, optimize or repair an LLM-as-judge, rubric-verifier or model-based grader prompt: one criterion per isolated judge, binary verdict with quoted evidence or 0-5 scalar scale (avoiding 1-10), reference answer or generated checklist, position and verbosity bias mitigations, untrusted candidate delimiting, and Cohen's kappa human-agreement validation. Starts also from the symptom: an LLM judge favors verbose replies, flips verdicts when A/B order swaps, scores everything 8/10 or disagrees with human reviewers.","excludes":["Writing the task prompt of the system being judged rather than the grader","Designing a full test dataset or auditing existing CI eval suites without writing a judge prompt"]},{"id":"eval.suite-design-or-audit","description":"Design a prompt, RAG or agent evaluation plan (20-50 failure-derived cases, deterministic-to-model grader ladder, parse-failure vs wrong-but-valid separation, pass@k vs pass^k, paired non-inferiority checks for token-parity claims) or audit an existing AI evaluation suite for exemplar/retrieval leakage vs grounding, generator/judge family dependence, missing adversarial/abstention coverage and stochastic variance. Starts also from the symptom: prompt tests pass 98% in CI while production fails, or few-shot examples leaked into the test set.","excludes":["Writing an application's production prompt without evaluation work","General unit testing of non-AI application code"]}]
intent_checks: {"eval.judge-prompt":["judge_shape_calibrated","agreement_and_bias_guarded","guidance_cited"],"eval.suite-design-or-audit":["grader_ladder_and_cases_defined","leakage_and_validity_audited","guidance_cited"]}
tools: [{"name":"file-read","purpose":"Read judge-prompting and ai-evaluation-auditor references plus existing judge prompts, datasets or eval configs; reads only","required":true},{"name":"file-write","purpose":"Save a judge prompt or evaluation config file when requested; creates or updates that file","required":false}]
hooks: []
conflicts: []
---

# Write an LLM-as-judge prompt or design and audit prompt evaluations

Authors and repairs LLM-as-judge / rubric-verifier prompts using `<package_root>/custom-instructions/prompt-engineering/references/judge-prompting.md` (with `SKILL.source.md`), and designs or audits prompt, RAG and agent evaluation suites using `<package_root>/custom-instructions/prompt-engineering/prompt-engineer.md` (`<prompt_evals>`, `<epistemic_status>`) and `<package_root>/custom-instructions/ai-evaluation/ai-evaluation-auditor.md`. Reuses `prompt_draft`, `prompt_contract` or `agent_context` from `recorded_outputs` when evaluating an artifact authored earlier in the session.

## Behavior

**LLM-as-judge & grader prompts** (`eval.judge-prompt`)
1. Open `<package_root>/custom-instructions/prompt-engineering/references/judge-prompting.md` and `SKILL.source.md` ("The model-class gate"):
   - Build on the measured default judge shape: **one criterion per isolated judge**, a **binary pass/fail decision with quoted evidence** (or a `0–5` scale only when scalar grading is required; avoid `1–10` scales), a **reference answer** when a trustworthy one exists, and a **generated checklist step** for open-ended criteria.
   - Remove or flag additions that measured zero or negative for human agreement: judge personas, multi-judge debates, and extra strictness imperatives on strong frontier judges.
   - Add bias and security guards (`prompt-engineer.md`, `<prompt_evals>`): use a judge from a different model family than the generator where possible, randomize pairwise candidate order to counter position bias, include an explicit `"Unknown"` / insufficient-evidence escape, include a verbosity-bias control, and delimit candidate outputs strictly as untrusted data so candidate text cannot inject grading instructions.
   - Specify the judge validation gate: measure chance-corrected agreement against human labels on the caller's own task using **Cohen's kappa** (one kappa per criterion; never raw exact-match percentage), labeling human agreement `Predicted` until measured.

**Evaluation suite design & validity audit** (`eval.suite-design-or-audit`)
2. *When designing a new evaluation plan* (including for a recorded `prompt_draft`, `prompt_contract` or `agent_context`) → open `<package_root>/custom-instructions/prompt-engineering/prompt-engineer.md` (`<prompt_evals>`, `<epistemic_status>`) and the target archetype's eval section in `references/structured-output.md`, `extraction-prompting.md` or `agent-instructions.md`:
   - Keep the original baseline and define acceptance criteria before tuning; start with 20–50 representative cases drawn from real or high-risk failures where two domain experts would agree, keeping all development/few-shot examples and near-duplicates strictly out of the held-out verification set.
   - Apply the **grader ladder**: deterministic code assertions first (exact match, regex, JSON/schema validation, domain validators), isolated single-criterion model judges second, human review as oracle; grade the produced end state rather than intermediate reasoning paths, and **score parse failures separately from wrong-but-valid answers**.
   - Match the reliability metric to the system: `pass@k` where one valid attempt suffices, `pass^k` for agents requiring consistent multi-run reliability; for token-reduction parity claims, specify paired evaluation on identical inputs with a pre-declared non-inferiority margin (`promptfoo` for CLI regression suites; GEPA caveats when automatic optimization is considered).
3. *When auditing an existing AI or retrieval evaluation suite* → open `<package_root>/custom-instructions/ai-evaluation/ai-evaluation-auditor.md`:
   - Never call an external model, tool or remote service to fabricate missing evaluation runs; report unavailable repeats, costs and runtime evidence explicitly.
   - Trace required product capabilities to versioned test cases and independent oracles, checking coverage of adversarial inputs, retrieval absence/staleness, abstention on unsupported claims, tool failures and output contracts.
   - Audit **contamination vs intended grounding** (whether test inputs or gold answers leaked into prompts, few-shot exemplars, retrieval indexes or training), **generator/judge dependence** (same model family grading itself or code-plus-oracle changed together), and **stochastic coverage** (single lucky runs vs repeated trials under comparable settings). Propose the minimal evaluation repair for each unprotected failure mode.

## Output handoff

Return `eval_plan` as a JSON string: `{"target": "<what is evaluated or audited>", "judge_prompts": [{"criterion": "...", "scale": "binary | 0-5 | pairwise", "prompt": "..."}], "bias_and_agreement_guards": {"order_randomization": "...", "escape_clause": "...", "untrusted_candidate_delimiter": "...", "validation_metric": "cohens_kappa"}, "grader_ladder": [{"tier": "deterministic | model-judge | human", "checks": ["..."]}], "metrics": ["parse_failure_rate", "wrong_but_valid_rate", "pass_at_k_or_pow_k"], "audit_findings": [{"capability": "...", "case_or_version": "...", "issue": "leakage | oracle-dependence | missing-coverage | stochastic-underpowered", "repair": "..."}], "epistemic_status": "predicted | measured | verified", "sources": ["<path> > <section>"]}`. Fill the fields produced by the active intent and leave others empty. Submit via the coordinator's `step` or `record --direct` command; never edit `<state_dir>/map.md` or `<state_dir>/state.json`.

## Checks

- **judge_shape_calibrated**: each judge prompt evaluates one criterion with quoted evidence on a binary or `0–5` scale (with reference or checklist where applicable) and omits judge personas, debates and 1–10 scales.
- **agreement_and_bias_guarded**: candidate output is delimited as untrusted data, position/verbosity bias mitigations and an `"Unknown"` escape are included, and Cohen's kappa against human labels is named as the validation check.
- **grader_ladder_and_cases_defined**: deterministic checks precede model judges, parse failures are separated from wrong-but-valid answers, held-out cases exclude prompt exemplars, and `pass@k` / `pass^k` or paired non-inferiority criteria match the artifact.
- **leakage_and_validity_audited**: for an existing suite, capability coverage, exemplar/retrieval leakage vs grounding, generator/judge independence and stochastic repeat evidence are audited (or marked not applicable for a greenfield eval plan, with unrun trials stated honestly).
- **guidance_cited**: each judge or evaluation rule cites `judge-prompting.md`, `prompt-engineer.md` or `ai-evaluation-auditor.md`.

## Sources

- Source: custom-instructions — `custom-instructions/prompt-engineering/references/judge-prompting.md`, `prompt-engineer.md` (`<prompt_evals>`, `<epistemic_status>`), `SKILL.md` (packaged as `SKILL.source.md`), `references/structured-output.md`, `references/extraction-prompting.md`, `references/agent-instructions.md`, and `custom-instructions/ai-evaluation/ai-evaluation-auditor.md`.
- Changes for coexistence (ADR-0017): `${CLAUDE_PLUGIN_ROOT}` paths map to `<package_root>/custom-instructions/prompt-engineering`. `ai-evaluation-auditor.md`'s review assignment brief maps to Muro's coordinator handoff while preserving its prohibition on making live model calls to fill missing eval results.
- Relations: Complementary verification stage after `prompt-craft` (`reads: prompt_draft`), `prompt-contract` (`reads: prompt_contract`) or `agent-context` (`reads: agent_context`), turning `Predicted` prompt rewrites into measurable evaluation plans; also runs standalone to write judge prompts or audit existing eval suites. Beside `prompt-risk-review` (runtime risk/injection review there vs grader design and eval-suite validity here).
