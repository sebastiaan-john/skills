@AGENTS.md

## Models

Do coupled work yourself. Delegate only fan-out: independent slices, broad exploration, or work larger than one context window. Routing lives in `~/.agents/skills/poteto-mode/references/harness.md` and overrides in `~/.agents/pstack-models.md`. Pass `model: "sonnet"` for exploration and bounded slices and `model: "opus"` when a slice needs stronger judgment; omit the override only for a role that needs Fable itself. A model I name in a request is an override for that request.

Computer use that needs Codex's browser or GUI runs through `codex exec` with a self-contained task. Check the delegate's result yourself; its self-report is not proof.

## Executor

Prefer connected Executor tools over local CLI credentials or browser setup. Read Executor's `skills({ name: "execute" })` guide, discover tools with `tools.search`, inspect inputs with `tools.describe.tool`, and use the full returned tool address. Use `connections.list` to identify accounts; check `ok` and verify the result before claiming success.

Use `runoneoffquery` for read-only database inspection and `run` for deployed functions. Connection access does not authorize production changes. Keep credentials inside the connector; never print them or ask for keys in chat. When a connector is missing, say which one rather than substituting a CLI and reporting its error. Per-project connection names live in that project's memory.

## Browser

When you need a browser yourself, use the `browse` CLI (Browserbase) with the `browse` skill loaded. Never use the Claude Code web/Chrome integration.

- `BROWSERBASE_API_KEY` is set, so the CLI defaults to remote. Pass `--local` for dev servers and trusted sites; reserve `--remote` for protected sites, CAPTCHAs, or proxies.
- Prefer `browse snapshot` over screenshots. Use a named `--session <name>` per task and `browse stop --session <name>` when done.
- For plain page reads or web search, `browse cloud fetch <url>` and `browse cloud search` beat driving a browser.

## Machines and projects

Machine addresses, gateways, and per-repo deploy surfaces are private. They live in `CLAUDE.local.md` next to this file (gitignored; the installer appends it) and in `~/.claude/projects/<repo>/memory/`. Read the memory index on the first task in a repo. When a session runs on a remote machine, the user is looking from elsewhere: publish previews and images to a reachable URL, never a localhost link.
