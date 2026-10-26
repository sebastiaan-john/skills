---
name: browse
description: Drive a local headless browser through the browse CLI to check your own UI change or read a page, where T3's preview tools are off limits.
compatibility: "Requires the browse CLI (`npm install -g browse`) and Chrome or Chromium on the machine."
license: MIT
allowed-tools: Bash
---

# Browse CLI

`browse` drives a headless Chrome on this machine. `AGENTS.md` (Proof) says when to use it instead of T3's `preview_*` tools. Run `browse <topic> --help` for exact flags before an unfamiliar command.

## Local only

Pass `--local` on every command that opens a page. A set `BROWSERBASE_API_KEY` makes Browserbase's remote browser the default, and this stack does not use it. `--local --headed` shows the window when you need to watch it.

## Sessions

Give each task its own `--session <name>` (`-s`) and `browse stop --session <name>` when done. Commands without a session share `default`, so parallel tasks overwrite each other's page. If `BROWSE_SESSION` is set, every command already targets it.

## Workflow

```bash
browse open http://localhost:5173/settings --local --session settings-check
browse snapshot --session settings-check
browse click @0-5 --session settings-check
browse screenshot --session settings-check --path "/path/to/scratch/settings-after.png"
browse stop --session settings-check
```

- Prefer `browse snapshot` over screenshots for reading the page; take a screenshot when the reply or PR needs visual proof.
- `browse snapshot` returns refs like `@0-5`. Refs change on every snapshot: after a click, submit, navigation, or re-render, take a new snapshot before using another ref. Element commands also accept selectors and XPath.
- `browse screenshot` without `--path` saves `screenshot-<timestamp>.png` in the working directory. Avoid `--base64` in agent loops.
- `--headed` is sticky for a running session; stop it before switching.
- `browse tab close` refuses to close the last tab.

## Troubleshooting

- Never retry a failing command unchanged. Init failures are cached for several seconds. Run `browse doctor --json`, then change approach, or `browse stop --force` and start fresh.
- "No active page": `browse status --session <name>`, then `browse open <url> --local --session <name>`.
- "No Chrome or Chromium found": install Chrome, or attach to a running one with `--cdp <port>`.
- 401 Unauthorized: the command went remote because `BROWSERBASE_API_KEY` is set. Add `--local`.
