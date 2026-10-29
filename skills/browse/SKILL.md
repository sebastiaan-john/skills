---
name: browse
description: Drive a local headless browser through the browse CLI to check your own UI change or read a page, where T3's preview tools are off limits.
compatibility: "Requires the browse CLI (`npm install -g browse`) with `stagehand-lifeline.patch` applied, and Chrome or Chromium on the machine."
license: MIT
allowed-tools: Bash
---

# Browse CLI

`browse` drives a headless Chrome on this machine. `AGENTS.md` (Proof) says when to use it instead of T3's `preview_*` tools. Run `browse <topic> --help` for exact flags before an unfamiliar command.

## Local only

Pass `--local` on every command that opens a page. A set `BROWSERBASE_API_KEY` makes Browserbase's remote browser the default, and this stack does not use it. `--local --headed` shows the window when you need to watch it.

## Sessions

Give each task its own `--session <name>` (`-s`) and `browse stop --session <name>` when done, including after a failed `open`. Each session is a background daemon with no idle timeout, so a forgotten one holds its Chrome until someone stops it. Commands without a session share `default`, so parallel tasks overwrite each other's page. If `BROWSE_SESSION` is set, every command already targets it.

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

## Chrome lifeline patch

Stagehand starts Chrome in its own process group and closes it only on `browse stop`, SIGTERM, or SIGINT. A daemon that crashes or gets SIGKILL or SIGHUP leaves its Chrome running for good. `stagehand-lifeline.patch` in this skill fixes that: Chrome now exits when its daemon does, however the daemon dies. Do not upgrade `browse` because of its update notice. After anyone reinstalls it, reapply the patch:

```bash
patch -N "$(npm root -g)/browse/node_modules/@browserbasehq/stagehand/dist/index.mjs" < ~/.agents/skills/browse/stagehand-lifeline.patch
```

"Ignoring previously applied" means it is already in place.

## Troubleshooting

- Never retry a failing command unchanged. Init failures are cached for several seconds. Run `browse doctor --json`, then change approach, or stop the session and start fresh.
- `browse stop` says the daemon is not responding: `kill "$(cat "$TMPDIR/browse-driver-$(id -u)/<session>.pid")"`, then `browse stop --session <name> --force`. `--force` alone only deletes the daemon's socket and pid files and leaves the daemon and its Chrome running.
- Every session fails with "Stagehand initialization timed out" or "Chrome exited before its debugging port was ready": run `timeout 5 pbpaste`. If that times out, the macOS clipboard service is hung, and Chrome blocks on it at startup. `killall pboard` fixes it; launchd starts a fresh one.
- "No active page": `browse status --session <name>`, then `browse open <url> --local --session <name>`.
- "No Chrome or Chromium found": install Chrome, or attach to a running one with `--cdp <port>`.
- 401 Unauthorized: the command went remote because `BROWSERBASE_API_KEY` is set. Add `--local`.
