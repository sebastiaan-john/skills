@AGENTS.md

## Models

Do coupled work yourself. Delegate only fan-out: independent slices, broad exploration, or work larger than one context window. Routing lives in `~/.agents/skills/poteto-mode/references/harness.md` and per-role choices in `~/.agents/pstack-models.md`. Delegates run Opus 5.5 or GPT-6.1 Sol; Fable 5.1 and GPT-6 Astra are only for a final-verdict seat. A model I name in a request is an override for that request.

Computer use that needs Codex's browser or GUI runs as a Codex delegate with a self-contained task. Check the delegate's result yourself; its self-report is not proof.

## Browser

When you need a browser yourself, use the `browse` CLI (Browserbase) with the `browse` skill loaded. Never use the Claude Code web/Chrome integration. Inside T3 Code, the `preview_*` tools are the browser; use them first and fall back to `browse` only when they are absent or report unsupported.
