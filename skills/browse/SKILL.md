---
name: browse
description: Drive a local headless browser through the browse CLI to check your own UI change or read a page, where T3's preview tools are off limits.
compatibility: "Requires the browse CLI (`npm install -g browse`) with `stagehand-lifeline.patch` and `daemon-idle-timeout.patch` applied, and Chrome or Chromium on the machine."
license: MIT
allowed-tools: Bash
---

# Browse CLI

`browse` drives a headless Chrome on this machine. `AGENTS.md` (Proof) says when to use it instead of T3's `preview_*` tools. Run `browse <topic> --help` for exact flags before an unfamiliar command.

## Local only

Pass `--local` on every command that opens a page. A set `BROWSERBASE_API_KEY` makes Browserbase's remote browser the default, and this stack does not use it. `--local --headed` shows the window when you need to watch it.

## Sessions

Give each task one `--session <name>` (`-s`) and reuse it for every page the task visits; never open a session per page. Run `browse stop --session <name>` when the task ends, on failure as well as success, including after a failed `open`. Commands without a session share `default`, so parallel tasks overwrite each other's page. If `BROWSE_SESSION` is set, every command already targets it.

Each session is a daemon plus a headless Chrome (typically 300 MB to 1.5 GB of RAM, and a hung renderer can peg a core). With `daemon-idle-timeout.patch` applied, a daemon exits after 30 min without a command. Keep concurrent sessions low and reopen a session if it has timed out instead of assuming it survived.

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

## Patches

Two patches in this skill fix session lifetime in browse (verified on 0.11.2 and 0.11.3). Before upgrading, check that both still apply with `patch -N --dry-run` on the same paths; after any install or upgrade, reapply both:

```bash
root="$(npm root -g)/browse"
patch -N "$root/node_modules/@browserbasehq/stagehand/dist/index.mjs" < ~/.agents/skills/browse/stagehand-lifeline.patch
patch -N "$root/dist/lib/driver/daemon/server.js" < ~/.agents/skills/browse/daemon-idle-timeout.patch
```

"Ignoring previously applied" means it is already in place.

- `stagehand-lifeline.patch`: Stagehand starts Chrome in its own process group and closes it only on `browse stop`, SIGTERM, or SIGINT. A daemon that crashed or got SIGKILL or SIGHUP left its Chrome running for good. Now Chrome exits when its daemon does, however the daemon dies.
- `daemon-idle-timeout.patch`: the daemon had no idle timeout, and a hung Chrome stalled its shutdown forever, so `browse stop` and SIGTERM did nothing. Now the daemon shuts down after 30 min without a client connection (`BROWSE_DAEMON_IDLE_MS` overrides it) and exits at most 20 s after any shutdown starts.

## Troubleshooting

- Never retry a failing command unchanged. Init failures are cached for several seconds. Run `browse doctor --json`, then change approach, or stop the session and start fresh.
- `browse stop` says the daemon is not responding: `kill "$(cat "$TMPDIR/browse-driver-$(id -u)/<session>.pid")"`, then `browse stop --session <name> --force`. `--force` alone only deletes the daemon's socket and pid files and leaves the daemon and its Chrome running.
- Every session fails with "Stagehand initialization timed out" or "Chrome exited before its debugging port was ready": run `timeout 5 pbpaste`. If that times out, the macOS clipboard service is hung, and Chrome blocks on it at startup. `killall pboard` fixes it; launchd starts a fresh one.
- "No active page": `browse status --session <name>`, then `browse open <url> --local --session <name>`.
- "No Chrome or Chromium found": install Chrome, or attach to a running one with `--cdp <port>`.
- 401 Unauthorized: the command went remote because `BROWSERBASE_API_KEY` is set. Add `--local`.
