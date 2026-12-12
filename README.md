# MPrompting

A plugin for writing and optimizing prompts, built with [Muro](https://github.com/acaprino/muro) (`.mp`) for Claude Code, Codex, OpenCode, Pi, Hermes Agent, Antigravity CLI and VS Code Copilot.

`mprompting.mp` is the only source. Pushing it to `main` validates it, rebuilds from packaged inputs, runs the lab and tests, regenerates `mprompting/`, `.claude-plugin/marketplace.json`, `.agents/plugins/marketplace.json` and `releases/<tag>.md`, and publishes the GitHub Release (`mprompting-v<version>`). Never edit a generated path by hand: change the file in Muro.

## What it does

One skill, `mprompting`. Ask in your own words; it picks the job.

| Job | Example request |
| --- | --- |
| Write or fix a prompt | "This prompt returns paragraphs, I want one label. Fix it." |
| Choose a prompting technique | "Few-shot or chain-of-thought for this problem?" |
| Write a task for a coding agent | "Turn this ticket into a prompt I can paste into a coding agent, with tests as proof." |
| Design an agent's context and tools | "Write the system prompt and tool definitions for a research agent." |
| Review a prompt for risk | "Can a user make my chatbot reveal its instructions?" |

The source methods load on demand and require no API key. Muro supplies discovery instructions and the local coordinator for supported hosts.

## What it absorbs

| Source | Pin | License | What it became |
| --- | --- | --- | --- |
| [dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) | `head`, commit `5767372` | MIT | Four capabilities that open the guide's English pages by file and section: introduction, techniques, Prompt Hub, agents, risks |
| [pengqianhan/open-paper-skills](https://github.com/pengqianhan/open-paper-skills), skill `writing-great-prompt` | `head`, commit `ece1b29` | MIT | One capability, `prompt-contract` |

## Limits

- The guide's figures are not packaged: its repository states no licence for the ones it reproduces from papers. Capabilities work from the pages' text and say where a page's example is only in a figure.
- The guide's notes on single models, its research lists, its application recipes and its notebooks are not part of this plugin.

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
