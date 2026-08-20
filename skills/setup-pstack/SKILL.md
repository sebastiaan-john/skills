---
name: setup-pstack
description: Configure which engines pstack uses per role. Detects the model CLIs available on this machine and writes ~/.agents/pstack-models.md, which overrides the skill defaults. Use for /setup-pstack, "configure pstack models", or changing pstack's model choices.
---

# Setup pstack

Write `~/.agents/pstack-models.md`, a config file that sets pstack's engine per role. The skills read it and fall back to their inline defaults when a line is absent, so this is an override layer, not a requirement. Both Claude Code and Codex read the same file; spawning mechanics live in the delegation guide (`~/.agents/skills/poteto-mode/references/harness.md`).

## Engine values

- `claude:<model>` where `<model>` is `fable`, `opus`, `sonnet`, or `haiku`.
- `codex:<model>` where `<model>` is a Codex CLI model slug (e.g. `gpt-5.6-sol`).
- `inherit` (alias `auto`): the role runs on the parent harness model, no override.

## Steps

### 1. Detect available engines

- `claude:*` engines are available when the `claude` CLI is on PATH (`which claude`) or you are running inside Claude Code.
- `codex:*` engines are available when the `codex` CLI is on PATH (`which codex`) or you are running inside Codex. Read the default model from `~/.codex/config.toml` (`model = ...`) as the confirmed codex slug.
- Never write an engine you have not confirmed. `inherit` and `auto` are always valid.

### 2. Load current state

The default role-to-engine mapping is the file shape shown in step 5 below. If `~/.agents/pstack-models.md` already exists, read it and treat its values as the current choices. Otherwise start from those defaults.

### 3. Map and confirm

Show every role with its current engine, marking any engine whose CLI was not detected as needing a choice. Ask whether to accept as-is or change specific roles, offering the detected engines plus `inherit` and `auto` as the options. For panel roles (how critics, arena runners, architect runners, interrogate reviewers) the value is a list, and one delegate runs per entry, alias entries included, so the list length sets the count. `arena cross-judge pool` is also a list, but Arena selects one value from it whose model family differs from the parent's when possible. `swarm workers` is the default engine for every worker unless a race or comparison assigns another engine per arm.

### 4. Validate

Every engine written must have its CLI detected; `inherit` and `auto` always pass. If a chosen engine is not available, stop and ask again. A config pointing at a CLI the user cannot run breaks every delegation that reads it.

### 5. Write the config

Write `~/.agents/pstack-models.md` with one line per role, using the same labels poteto-mode uses. Overwrite the whole file so re-runs stay idempotent. Shape:

```
# pstack per-role engine choices (overrides skill defaults). One line per role.
# Delete a line to fall back to the skill default. `inherit` or `auto` as a value:
# the role runs on the parent harness model. Alias entries in a panel list still
# count toward its fan-out. Engine syntax: claude:<model> | codex:<model> | inherit.
feature, refactoring: inherit
bug-fix: codex:gpt-5.6-sol
perf-issue: codex:gpt-5.6-sol
hillclimb: codex:gpt-5.6-sol
judgment and prose: claude:fable
hardest tasks: claude:fable
how explorer: inherit
how explainer: claude:fable
how critics: claude:fable, codex:gpt-5.6-sol, claude:opus
why investigators: inherit
why synthesizer: claude:fable
reflect tooling: codex:gpt-5.6-sol
reflect judgment, divergent, synthesizer: claude:fable
arena runners: claude:fable, codex:gpt-5.6-sol, claude:opus
arena cross-judge pool: claude:fable, codex:gpt-5.6-sol, claude:opus
swarm workers: inherit
architect runners: claude:fable, codex:gpt-5.6-sol, claude:opus
interrogate reviewers: claude:fable, codex:gpt-5.6-sol, claude:opus
```

### 6. Confirm

Tell the user the config was written and that skills read it at run time. Re-running this skill updates it.

### 7. Offer a verification skill (optional)

Check whether the project has a way to drive the real app for proof (a `verify-*` skill, or an existing harness). If not, offer once: "want a project-local verification skill, so agents can drive the app the way a user does and prove changes work? I can generate one with /create-verification-skill." On yes, invoke `/create-verification-skill`. On no, move on without pushing.
