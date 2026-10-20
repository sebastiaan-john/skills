---
name: setup-pstack
description: Configure pstack's per-role model choices when the user asks to change model routing.
---

# Setup pstack

Maintain `pstack-models.md` at the skills repo root, installed to `~/.agents/pstack-models.md` by `install.sh`: role overrides read by pstack skills in every harness. It is optional; the defaults in `../poteto-mode/references/harness.md` work without it, and delegation itself is for fan-out work, not a default step. Edit the repo copy and reinstall so every machine gets the same routing; a direct edit of the installed copy lasts until the next install.

## Steps

1. Read the current file and the user's requested change. Preserve unrelated lines and comments.
2. Establish that each requested model is available through the harness's capability listing. Do not launch a full panel to validate a config.
3. Apply explicit choices without a second confirmation round. When asked for a recommendation, offer the alternatives that matter for cost or quality and ask only for the preference that changes the config.
4. Write the role lines, read the file back, and report what changed and anything unverified. Do not install providers or modify authentication.

## Config shape

`pstack-models.md` names the engine per role. The standing choice is Opus 5.5 and GPT-6.1 Sol for every delegate, with Fable 5.1 and GPT-6 Astra only in `arena cross-judge pool`. `inherit` selects the parent model. An effort suffix such as `claude:opus(high)` sets the reasoning level where the harness exposes one.

Worker roles are `swarm workers`, `how explorer`, `why investigators`, and `review lanes`. Panel roles are `arena runners`, `arena cross-judge pool`, `architect runners`, and `review panel`. A comma-separated list selects the engines for the comparison. `arena cross-judge pool` supplies options for one judge, not one judge per entry. `review panel` names the engines that rerun each lane when `review` adds a panel.
