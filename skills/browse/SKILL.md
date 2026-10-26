---
name: browse
description: Drive a browser, fetch or search the web, or manage Browserbase resources through the browse CLI.
compatibility: "Requires the browse CLI (`npm install -g browse`). Remote Browserbase sessions and cloud API commands require `BROWSERBASE_API_KEY`. Local mode uses Chrome/Chromium on the machine."
license: MIT
allowed-tools: Bash
metadata:
  openclaw:
    requires:
      bins:
        - browse
    install:
      - kind: node
        package: browse
        bins: [browse]
    homepage: https://github.com/browserbase/stagehand/tree/main/packages/cli
---

# Browse CLI

`browse` drives a local or Browserbase-hosted browser and wraps the Browserbase cloud APIs (fetch, search, sessions, contexts, Functions, templates). Run `browse <topic> --help` for exact flags before an unfamiliar command. If `which browse` fails, run `npm install -g browse`.

## Browser target

Pick the target per command: `--local`, `--local --headed`, `--remote`, `--remote --verified --proxies`, `--auto-connect`, or `--cdp <port|ws-url>`. Driver commands auto-start the daemon.

- `--auto-connect` attaches to an already-running debuggable Chrome with its cookies and logins. Use it only when the user asks for that.
- `--local` needs Chrome or Chromium on the machine. In containers, CI, and sandboxes without one, use `--remote`. If `--local` fails with "No Chrome or Chromium found" and `BROWSERBASE_API_KEY` is set, switch to `--remote` and stay there.
- A set `BROWSERBASE_API_KEY` makes `--remote` the default. Remote and cloud commands need it.
- `--verified` and `--proxies` apply only to `--remote`. `--verified` needs a Browserbase Scale plan. `browse open <url> --remote --verified --proxies` keeps the session identity, so `browse status` and `browse doctor` report the session ID and live-view URL. Use `browse cloud sessions create` plus `--cdp` only for options `open` lacks (region, keep-alive, contexts, a full `--stdin` body).
- A running session keeps its mode. `--headed`, `--verified`, and `--proxies` are sticky: a conflicting flag on a running session fails until you `browse stop --session <name>` or use another session.

Use `--local` for dev servers, localhost, and trusted sites; reserve `--remote` for protected sites, CAPTCHAs, and proxies. Prefer `browse snapshot` over screenshots.

## Sessions

Give each task its own `--session <name>` and `browse stop --session <name>` when done. Every browser command takes `--session <name>` (`-s`). `BROWSE_SESSION` sets the default, and commands with neither share the `default` session, so parallel tasks without a name overwrite each other's active page. If `BROWSE_SESSION` is already set, every command already targets it: pass `--session` only to deliberately target a different session.

## Workflow

```bash
browse open https://example.com --session research --local
browse snapshot --session research
browse click @0-5 --session research
browse type "hello" --session research
browse snapshot --session research
browse stop --session research
```

`browse snapshot` returns refs like `@0-5` for element commands. Refs refresh on every snapshot: after a click, submit, navigation, or re-render, take a new snapshot before using another ref. When no ref fits, element commands also accept selectors and XPath.

Command gotchas:

- `browse snapshot --full` adds the ref maps (`xpathMap`, `urlMap`).
- `browse screenshot` saves `screenshot-<timestamp>.png` and prints `{ "saved": "<path>" }`. `--path` picks the file. Avoid `--base64` in agent loops.
- `browse tab close` refuses to close the last tab.
- `browse doctor --json` gives structured diagnostics for another agent or CI.

## Cloud APIs

For a plain page read or a web search, `browse cloud fetch` and `browse cloud search` beat driving a browser.

- `browse cloud fetch <url>` returns markdown by default. `--format raw` returns the original body; `--format json --schema <schema>` extracts structured data.
- `browse cloud search "<query>"` returns web search results.
- Contexts persist cookies and local storage (logins) across sessions. `browse cloud contexts create --name github` saves a local alias, and `browse cloud contexts add github <context-id>` names an existing context. Use the name anywhere a context ID is accepted: `browse cloud sessions create --context-id github --persist`.
- `browse functions` and `browse templates` build, publish, and scaffold Browserbase Functions and starter templates. Their `--help` lists the commands.

## Browse.sh skills

Browse.sh is a catalog of site-specific automation skills, one task on one site each, identified by a `<domain>/<task>` slug. An installed skill encodes a proven strategy for that site (API endpoints, selectors, anti-bot handling).

Search the catalog first when the user asks for a task on a specific website, a task in a common category (flights, food delivery, reviews, recipes, tickets, jobs, shopping), or whether a skill exists for something.

```bash
browse skills find yelp.com                     # 1. exact domain
browse skills find yelp                         # 2. site name
browse skills find reviews                      # 3. task keyword, then synonyms (flights/travel, food/restaurants)
browse skills find food --format table --limit 5
browse skills add yelp.com/extract-reviews-2ikb22
```

- Querying an exact slug prints its full description and install command.
- Each result names its method (`api`, `fetch`, `browser`, or `hybrid`). Install counts show which skills are proven.
- Slugs often end in a generated suffix (`-2ikb22`). Install only with an exact slug copied from `list` or `find` output.
- Output is JSON when piped. JSON ignores `--limit`, and `browse skills list --json` returns the whole catalog, so narrow with `find` or use `--format table --limit <n>`.
- An added skill loads in future sessions. If `browse skills add` fails on `npx`, install Node.js and rerun.

## Troubleshooting

- Never retry a failing command unchanged. Init failures are cached for several seconds, so instant retries return the same error. Run `browse doctor --json`, then change approach: fix the key, switch `--local`/`--remote`, or `browse stop --force` and start fresh.
- "No active page": run `browse status --session <name>`, then `browse open <url> --session <name>` or `browse tab new <url> --session <name>`. Use `browse stop --force` if the daemon is stale.
- 401 Unauthorized on a driver command: the set `BROWSERBASE_API_KEY` made it remote. Fix the key at https://browserbase.com/settings, unset it, or pass `--local`.
- Remote command fails: check `BROWSERBASE_API_KEY` with `browse cloud projects list`.
- Chrome not found: use `--remote`, install Chrome, or attach with `--cdp`.
