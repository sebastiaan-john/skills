---
name: setup-pstack
description: Configure pstack's per-role model choices when the user asks to change model routing.
---

# Setup pstack

Maintain `pstack-models.md` at the skills repo root, installed to `~/.agents/pstack-models.md` by `install.sh`: role overrides read by pstack skills in every harness. See [the delegation guide](../poteto-mode/references/harness.md) for missing roles. Edit the repo copy and reinstall so every machine gets the same routing; a direct edit of the installed copy lasts until the next install.

## Steps

1. Read the current file and the user's requested change. Preserve unrelated lines and comments.
2. Establish that each requested model is available through the harness's capability listing. Do not launch a full panel to validate a config.
3. When asked for a recommendation, offer the alternatives that matter for cost or quality and ask only for the preference that changes the config.
4. Write the role lines, read the file back, and report what changed and anything unverified. Do not install providers or modify authentication.

## Config shape

Use the engine syntax in the config header. `swarm workers` and `review lanes` each select a single worker. `review panel` adds one reviewer per engine for an explicit panel. `arena runners`, `architect runners` and `council members` select groups. `arena cross-judge pool` selects one judge outside the lead provider. Use concrete engines in that pool and in `default workers`.
