# MPrompting

A plugin for writing and optimizing prompts, built with [Muro](https://github.com/acaprino/muro) (`.mp`) for Claude Code, Codex, OpenCode, Pi, Hermes Agent, Antigravity CLI and VS Code Copilot.

`mprompting.mp` is the only source. Pushing it to `main` validates it, rebuilds from packaged inputs, runs the lab and tests, regenerates `mprompting/`, `.claude-plugin/marketplace.json`, `.agents/plugins/marketplace.json` and `releases/<tag>.md`, and publishes the GitHub Release (`mprompting-v<version>`). Never edit a generated path by hand: change the file in Muro.

## What it does

One skill, `mprompting`. Ask in your own words; it picks the job.

| Job | Example request |
| --- | --- |
| Write, optimize or configure a prompt | "My Gemma-3-12B extraction prompt emits broken JSON 20% of the time; give me reliability vs token-cost variants." |
| Choose a prompting or token-efficient technique | "Few-shot, chain-of-thought or Chain of Draft for this problem on our model?" |
| Write a task contract for a coding agent | "Turn this ticket into a prompt I can paste into a coding agent, with tests as proof." |
| Design agent context, tools or skill triggers | "Write the system prompt, tool schemas and calibrated SKILL.md trigger description for a research agent." |
| Review a prompt or tool boundary for risk | "Can an incoming email hijack our support agent's refund tool or reveal its instructions?" |
| Write an LLM-as-judge prompt or audit evals | "Write an isolated binary judge prompt for policy compliance and check our eval suite for leakage." |
| Audit or author durable `AGENTS.md` / `CLAUDE.md` | "Audit our repository's AGENTS.md against pyproject.toml and CI for stale test commands." |

The source methods load on demand and require no API key. Muro supplies discovery instructions and the local coordinator for supported hosts.

## What it absorbs

| Source | Pin | License | What it became |
| --- | --- | --- | --- |
| [dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) | `head`, commit `5767372` | MIT | Foundational elements, 18 techniques, Prompt Hub templates, agent/workflow concepts and risk basics across four capabilities |
| [pengqianhan/open-paper-skills](https://github.com/pengqianhan/open-paper-skills), skill `writing-great-prompt` | `head`, commit `ece1b29` | MIT | One capability, `prompt-contract` |
| Owner `custom-instructions/` (22 Markdown files, Daodan prompting & audit suite) | digest `4c2bdf1ef9f2` | MIT | 2026 model-class gate, behavioral-contract & 3-pole variant-frontier optimizer, structured-output enforcement ladder, extraction shapes, 14 reasoning/token-efficient patterns, empirical agent/tool rules, skill/subagent trigger calibration, causal AI-boundary audit, plus `judge-and-evals` and `project-instructions` |

## Limits

- The guide's figures are not packaged: its repository states no licence for the ones it reproduces from papers. Capabilities work from the pages' text and the `custom-instructions/` references, and say where a guide page's example is only in a figure.
- DAIR.AI's legacy single-model pages, research reading lists, external application recipes and API-key notebooks are not part of this plugin; 2026 vendor prompting rules travel via `custom-instructions/prompt-engineering/references/model-guidance.md`.

## Install

- **Muro desktop:** Sync, **Add plugin**, `https://github.com/acaprino/mprompting` (or choose `mprompting.mp` locally).
- **Claude Code:**
  ```sh
  claude plugin marketplace add acaprino/mprompting
  claude plugin install mprompting@mprompting
  ```
- **Codex:**
  ```sh
  codex plugin marketplace add acaprino/mprompting
  codex plugin add mprompting@mprompting
  ```
- **Other harnesses:** follow `mprompting/adapters/<harness>/INSTALL.md`, or run `muro project extract mprompting.mp --harness <harness> --out <dir>`.

## Store lab

For each new version, the [release workflow](.github/workflows/release.yml) checks
the project, rebuilds from packaged inputs, replays the carried plugin and runs the
store tests before publication. The [local procedure](AGENTS.md) explains how to
inspect missing intents and ambiguous alternatives. Replay uses declared answers.
Evaluate model routing and activation separately.
