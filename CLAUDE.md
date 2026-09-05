@AGENTS.md

## Subagent models

- Default Claude subagents to Opus 5.0 for cost control. Pass `model: 'opus'` on native Agent calls and in Workflow `agent()` options. Do not inherit Fable for ordinary work. Honor explicit user or per-role model choices; reserve Fable for the hardest design, verification, or judgment tasks. When the parent is Fable and that extra capability is warranted, omit the model override; otherwise select a supported Fable model explicitly.
- Prefer native Agent calls when they provide the required tools. Resolve model values against the current tool schema rather than assuming every CLI model ID works in Agent calls. Reuse a relevant delegate for follow-up; start fresh when independence or a different scope matters.
- For computer use that needs Codex's browser or GUI capabilities, delegate through `codex exec` with a self-contained task and the configured Codex model. Use a wrapper agent only when the calling workflow needs one to run the CLI. Check the available capabilities and return verified results; do not hard-code an old Codex model or assume the delegate's self-report proves success.

## Browser

When you need a browser yourself, use the `browse` CLI (Browserbase). Load the `browse` skill first. Never use the Claude Code web/Chrome integration.

- `BROWSERBASE_API_KEY` is set, so the CLI defaults to remote (billed cloud sessions). Pass `--local` explicitly for dev servers and trusted sites; reserve `--remote` for protected sites, CAPTCHAs, or proxies.
- Prefer `browse snapshot` (accessibility tree with clickable refs) over screenshots; use a named `--session <name>` per task and `browse stop --session <name>` when done.
- For plain page reads or web search, `browse cloud fetch <url>` / `browse cloud search` beat driving a browser.
