@AGENTS.md

## Models

Model routing for delegates lives in `~/.agents/skills/poteto-mode/references/harness.md` and the optional overrides in `~/.agents/pstack-models.md`. Pass `model: "opus"` on ordinary Agent calls; omit the override only for a role that needs the parent model.

Computer use that needs Codex's browser or GUI runs through `codex exec` with a self-contained task. Check the delegate's result yourself; its self-report is not proof.

## Browser

When you need a browser yourself, use the `browse` CLI (Browserbase) with the `browse` skill loaded. Never use the Claude Code web/Chrome integration.

- `BROWSERBASE_API_KEY` is set, so the CLI defaults to remote. Pass `--local` for dev servers and trusted sites; reserve `--remote` for protected sites, CAPTCHAs, or proxies.
- Prefer `browse snapshot` over screenshots. Use a named `--session <name>` per task and `browse stop --session <name>` when done.
- For plain page reads or web search, `browse cloud fetch <url>` and `browse cloud search` beat driving a browser.
