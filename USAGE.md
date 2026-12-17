# MPrompting: how to use it

**Say what you want in your own words. There is one command and nothing to memorize.**

## Setup (2 minutes, once)

1. `claude plugin marketplace add acaprino/mprompting`
2. `claude plugin install mprompting@mprompting`
3. Start a new session.

## The one command

`/mprompting` followed by what you want. You can also skip the command and just ask: the plugin starts on its own when the request is about a prompt.

There is no `/prompt-enhance` or `/prompt-review`. The first words of your request do that job:

| You want | Type |
| --- | --- |
| Enhance or optimize a prompt | `/mprompting enhance this prompt and show me reliability vs token-cost variants: <paste it>` |
| Review a prompt or tool boundary | `/mprompting review this prompt and its tools for injection, leaking and confused-deputy risks: <paste it>` |
| A new prompt | `/mprompting write a prompt that summarizes meeting minutes in three sentences` |
| Pick a technique | `/mprompting few-shot, chain-of-thought or Chain of Draft for this problem?` |
| A task for a coding agent | `/mprompting turn this ticket into a prompt I can paste into a coding agent, with tests as proof` |
| Design an agent or skill trigger | `/mprompting write the system prompt, tool definitions and SKILL.md trigger description for a web research bot` |
| Write a judge or audit evals | `/mprompting write an LLM-as-judge prompt for policy compliance and check our eval suite for leakage` |
| Audit or write `AGENTS.md` / `CLAUDE.md` | `/mprompting audit our AGENTS.md against pyproject.toml and CI for stale test commands` |

You can ask for two things at once ("write it and tell me the risks"): it does them in order.

## The move that always works

Paste the prompt, paste one bad answer it gave, say what you wanted instead.

## Two things that improve the result

1. **Paste a bad output.** Without one it has to guess what is wrong.
2. **Say where the prompt goes:** into one model call, or into an agent that works on its own. If you do not say and it changes the result, it asks you one question.

## What you get back

- The prompt, ready to copy.
- The list of changes, each with its reason.
- What to test to see whether it works.

## When something is off

- **It does not start:** begin your request with `/mprompting` or "use mprompting".
- **It asks a question:** answer in one line and it continues.
- **You ask for facts about a model or a list of papers:** it does not hold them and says so.
- **The risk review never says "it is safe":** it says what stays exposed. That is by design.
