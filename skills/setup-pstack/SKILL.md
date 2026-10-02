---
name: setup-pstack
description: Configure pstack's per-role model choices and the Codex subagent defaults when the user asks to change model routing.
---

# Setup pstack

Maintain the two files that decide which model runs which role. Both are optional; the defaults in `../poteto-mode/references/harness.md` work without them, and delegation itself is for fan-out work, not a default step.

- `~/.agents/pstack-models.md`: role overrides read by pstack skills in either harness.
- `~/.codex/config.toml`: `agents.default_subagent_model` and `agents.default_subagent_reasoning_effort`, which Codex applies to every spawned agent without an explicit model. Claude Code needs no config; delegates pass `model` per call.

## Steps

1. Read the current files and the user's requested change. Preserve unrelated lines and comments.
2. Establish that each requested model is available: the native Agent tool's model list for Claude, `codex --help` and a bounded read-only `codex exec -m <model>` for Codex. Executable presence proves installation, not model access. Do not launch a full panel to validate a config.
3. Apply explicit choices without a second confirmation round. When asked for a recommendation, offer the alternatives that matter for cost or quality and ask only for the preference that changes the config.
4. Write the role lines, read the files back, and report what changed and anything unverified. Do not install providers or modify authentication.

## Config shape

`pstack-models.md` holds deliberate overrides only, not a copy of the defaults. `swarm workers: claude:sonnet` selects Sonnet from either harness for fan-out workers. `inherit` selects the parent model, which is Fable or Astra when that is the lead, so it is the expensive choice for a worker.

Panel roles are `how critics`, `arena runners`, `arena cross-judge pool`, `architect runners`, and `review panel`. A comma-separated list selects the engines for the comparison. `arena cross-judge pool` supplies options for one judge, not one judge per entry. `review panel` names the engines that rerun each lane when `review` adds a panel. `claude:default` and `codex:default` use the CLI's current configuration and may select a more expensive model than the delegate default.

Codex subagent defaults:

```toml
[agents]
default_subagent_model = "gpt-6-luna"
default_subagent_reasoning_effort = "high"
```
