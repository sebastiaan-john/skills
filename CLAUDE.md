@AGENTS.md

## Subagent models

- Default subagents to Opus 5.0: pass `model: 'opus'` on Agent tool calls and in Workflow `agent()` opts. Omit the param (inheriting Fable) only for the hardest design/verify/judge work.
- Computer use (driving a browser or GUI, visual verification): use GPT 5.6; it is very good at this. It's only reachable through the Codex CLI: run `codex exec` via Bash with a self-contained prompt (`~/.codex/config.toml` defaults to gpt-5.6 with the computer-use client wired in). The Agent/Workflow model param only takes Claude models, so inside a workflow spawn a thin wrapper agent whose prompt writes the codex prompt, runs `codex exec` via Bash, and returns the output verbatim.

## Browser

When you need a browser yourself, use the `browse` CLI (Browserbase). Load the `browse` skill first. Never use the Claude Code web/Chrome integration.

- `BROWSERBASE_API_KEY` is set, so the CLI defaults to remote (billed cloud sessions). Pass `--local` explicitly for dev servers and trusted sites; reserve `--remote` for protected sites, CAPTCHAs, or proxies.
- Prefer `browse snapshot` (accessibility tree with clickable refs) over screenshots; use a named `--session <name>` per task and `browse stop --session <name>` when done.
- For plain page reads or web search, `browse cloud fetch <url>` / `browse cloud search` beat driving a browser.
