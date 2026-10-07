@AGENTS.md

## Models

Do coupled work yourself. Delegate only fan-out: independent slices, broad exploration, or work larger than one context window. Routing lives in `~/.agents/skills/poteto-mode/references/harness.md` and overrides in `~/.agents/pstack-models.md`. Pass `model: "sonnet"` for exploration and bounded slices and `model: "opus"` when a slice needs stronger judgment; omit the override only for a role that needs Fable itself. A model I name in a request is an override for that request.

Computer use that needs Codex's browser or GUI runs through `codex exec` with a self-contained task. Check the delegate's result yourself; its self-report is not proof.

## Browser

When you need a browser yourself, use the `browse` CLI (Browserbase) with the `browse` skill loaded. Never use the Claude Code web/Chrome integration. Inside T3 Code, the `preview_*` tools are the browser; use them first and fall back to `browse` only when they are absent or report unsupported.

- `BROWSERBASE_API_KEY` is set, so the CLI defaults to remote. Pass `--local` for dev servers and trusted sites; reserve `--remote` for protected sites, CAPTCHAs, or proxies.
- Prefer `browse snapshot` over screenshots. Use a named `--session <name>` per task and `browse stop --session <name>` when done.
- For plain page reads or web search, `browse cloud fetch <url>` and `browse cloud search` beat driving a browser.
