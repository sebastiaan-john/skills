---
name: create-verification-skill
description: Generate a reusable project verification skill when requested or when reusable feature coverage is part of the task.
---

# Create a verification skill

Generate a project-local skill (`.agents/skills/verify-<app>/`) that drives the real app and proves behavior: launch it, exercise a feature the way a user would, and capture evidence. Write it for the next agent, who reads it cold, mid-task, and has never seen the app.

## 1. Interview the repo, not the user

Answer these from the codebase and only ask the user what you cannot observe:

- **Surface:** what does a user actually touch? A web UI, a CLI/TUI, a desktop app, an API, a mobile app, a library? A repo can have several; pick the primary one and note the rest.
- **Run:** how does the app start locally? Prefer the repo's own documented dev command (package scripts, Makefile, README quickstart). Note ports, env vars, seed data, auth.
- **Drive:** how can an agent interact with it programmatically? Existing harnesses first: Playwright/Cypress specs, expect scripts, PTY helpers, curl-able endpoints, a debug port. Only then pick a generic recipe: browser/CDP for web and Electron, a tmux/PTY harness for CLI/TUI, plain HTTP for services.
- **Observe:** what evidence can be captured? Screenshots, terminal transcripts, response bodies, logs, exit codes, DB state.
- **Isolate:** can two instances run side by side (ports, data dirs, profiles)? If not, say so in the generated skill: refusing to double-drive a shared instance beats corrupting the user's session.

If the checkout doesn't build or start as-is, fix that first (or report it precisely) before generating. When an irrelevant missing asset blocks startup (a static dir the API never serves, a sample config), the generated skill may create it, clearly marked as verification scaffolding, and remove it in cleanup.

## 2. Generate the skill

Use the project's existing canonical skill location. For a shared Claude/Codex/Antigravity project, write `.agents/skills/verify-<app>/SKILL.md` and expose it through a relative symlink at `.claude/skills/verify-<app>` when needed. Codex and Antigravity discover `.agents/skills`; do not create a second `.codex/skills` copy. Preserve an existing intentional layout and avoid duplicate registrations. Use YAML frontmatter (`name: verify-<app>` and a `description` that names the app, the surface, and when to reach for it; frontmatter is required for registration) and these sections, each grounded in what the interview actually found (no placeholders left):

- **Launch:** the exact command that starts the app for verification, and how to tell it's ready (a log line, a prompt). Launch reaches a usable state from an empty data directory, migrations and seed data included. Ready means usable: a health check can pass while init scripts still run. Include teardown. For a short-lived CLI or TUI there is no server to keep alive: launch means build the binary (or install deps) once, then start each drive in its own isolated PTY or tmux session.
- **Doctor:** one read-only check that answers "is this instance worth driving?" It covers process up, right version/build, port owned by us, auth valid. An agent runs this first whenever anything looks off.
- **Drive:** the harness recipe with real selectors/commands from this repo, not examples. Prefer stable handles (ARIA labels, data attributes, prompt strings, route paths) over coordinates and tab order.
- **Evidence:** what to capture for a proof and where it goes. State the proof standards: exercise the real user path, not internal setters or test-only endpoints; capture the action and the resulting state, not just the final screen; verify side effects (files written, rows inserted, messages sent) alongside what's visible; mocks only where a production boundary already isolates the external system. When the safe path is a dry-run or test mode, verify what it actually skips by observing (files, network, git refs) rather than trusting its name: some dry-runs still touch the network or open a browser.
- **Cleanup:** how to tear down instances the run created. Never kill by process name; kill what you started. Cleanup removes instances and scratch state, never the evidence: proof artifacts survive the teardown, in a location the skill names.
- **Helpers:** any script the skill ships is executable and its invocation is shown in the skill body. When agents keep writing throwaway scripts to drive the app, give the skill one small control CLI: a few commands that each do real work, `--dry-run` on anything destructive, errors that say what to do, and JSON output.

## 3. Seed the feature map

Create `features/README.md` in the generated skill folder plus one file per user-facing feature you can identify (aim for the top 3-5 to start, from routes, commands, menus, or docs). Follow the shape in [`references/feature-map-example/`](references/feature-map-example/), with a README index and one file per feature. Each file answers, from the user's point of view: what the feature is, how to reach it, how to drive it with the harness, and what observable end state proves it works. The four H2s are `Sub-features`, `How to get to it (user POV)`, `Driving it with <harness>`, and `Gotchas`. When the seed data lacks what a journey needs, the journey reports the failure and the reason goes in that feature's `Gotchas`; keep the journey as the user would take it. The map is the repo's maintained verification source; a proof that drives one convenient entry point is incomplete when the map lists others.

When the app lists its entry points in one place (a route tree, a command table, a menu definition), make the map checkable against it: each feature file names the entries it covers, and a helper in the skill lists the entries no file claims and exits non-zero when there are any. Record today's unclaimed entries in a file that only shrinks, and wire the helper into the repo's check command so a new entry point arrives with its map file.

## 4. Prove the generated skill before handing it over

Run its own instructions end to end once: launch, doctor, drive ONE mapped feature (one is enough; the map exists so later runs can cover the rest), capture evidence, clean up. After cleanup, confirm the evidence still exists at the named location. A cleanup that eats the proof fails this step. Fix what fails, and run the generated cleanup after every failed iteration too, so broken attempts don't strand processes and ports. When you proved the skill on a stand-in for the real target (a container for a fresh VM, a local stack for a remote one), list every setup step the stand-in did that the target will not; those stay unverified until a run on the target covers them.

## 5. Offer the maintenance loop

To catch drift, rerun this skill against the existing verification skill: re-read each feature from source, sweep recent commits for user-facing entry points the map lacks (name the source path before calling one missing), drive every feature live once, and ship at most one PR of proven corrections to the map and harness. End on one of three outcomes and say which: clean (full coverage, nothing to ship, no PR), changed (the one PR), or blocked (what stopped coverage). A feature you could not reach counts as covered only with the missing prerequisite and the route you tried. Edit only the verification skill's directory during that upkeep; a behavior the map describes that the app no longer does is either doc drift (fix the map) or a regression (report it).
