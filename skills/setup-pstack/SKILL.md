---
name: setup-pstack
description: Configure pstack's per-role model choices and the Codex subagent defaults when the user asks to change model routing.
---

# Setup pstack

Maintain the two files that decide which model runs which role. Both are optional; the defaults in `../poteto-mode/references/harness.md` work without them, and delegation itself is for fan-out work, not a default step.

- `pstack-models.md` at the skills repo root, installed to `~/.agents/pstack-models.md` by `install.sh`: role overrides read by pstack skills in every harness. Edit the repo copy and reinstall so every machine gets the same routing; a direct edit of the installed copy lasts until the next install.
- `~/.codex/config.toml`: `agents.default_subagent_model` and `agents.default_subagent_reasoning_effort`, which Codex applies to every spawned agent without an explicit model. Claude Code and T3 Code need no config; delegates pass the model per call, and T3 resolves an engine to a configured provider instance through `orchestrator_capabilities`.

## Steps

1. Read the current files and the user's requested change. Preserve unrelated lines and comments.
2. Establish that each requested model is available: the native Agent tool's model list for Claude, `codex --help` and a bounded read-only `codex exec -m <model>` for Codex, `orchestrator_capabilities` inside T3 Code. Executable presence proves installation, not model access. Do not launch a full panel to validate a config.
3. Apply explicit choices without a second confirmation round. When asked for a recommendation, offer the alternatives that matter for cost or quality and ask only for the preference that changes the config.
4. Write the role lines, read the files back, and report what changed and anything unverified. Do not install providers or modify authentication.

## Config shape

`pstack-models.md` names the engine per role. The standing choice is Opus 5.5 and GPT-6.1 Sol for every delegate, with Fable 5.1 and GPT-6 Astra only in `arena cross-judge pool`. `inherit` selects the parent model. An effort suffix such as `claude:opus(high)` sets the reasoning level where the harness exposes one; the delegation guide names the mapping per harness.

Worker roles are `swarm workers`, `how explorer`, `why investigators`, and `review lanes`. Panel roles are `arena runners`, `arena cross-judge pool`, `architect runners`, and `review panel`. A comma-separated list selects the engines for the comparison. `arena cross-judge pool` supplies options for one judge, not one judge per entry. `review panel` names the engines that rerun each lane when `review` adds a panel. `claude:default` and `codex:default` use the CLI's current configuration and may select a more expensive model than the delegate default.

Codex subagent defaults:

```toml
[agents]
default_subagent_model = "gpt-6.1-sol"
default_subagent_reasoning_effort = "high"
```
