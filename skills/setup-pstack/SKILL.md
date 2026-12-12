---
name: setup-pstack
description: Configure pstack's per-role model choices when the user asks to change model routing.
---

# Setup pstack

Maintain `pstack-models.md` at the skills repo root, installed to `~/.agents/pstack-models.md` by `install.sh`: role overrides read by pstack skills in every harness. It is optional; the defaults in `../poteto-mode/references/harness.md` work without it. Edit the repo copy and reinstall so every machine gets the same routing; a direct edit of the installed copy lasts until the next install.

## Steps

1. Read the current file and the user's requested change. Preserve unrelated lines and comments.
2. Establish that each requested model is available through the harness's capability listing. Do not launch a full panel to validate a config.
3. Apply explicit choices without a second confirmation round. When asked for a recommendation, offer the alternatives that matter for cost or quality and ask only for the preference that changes the config.
4. Write the role lines, read the file back, and report what changed and anything unverified. Do not install providers or modify authentication.

## Config shape

`pstack-models.md` names the engine per role; its header comment and `harness.md` give the engine syntax (`claude:<model>`, `codex:<model>`, `antigravity:<model>`, `inherit`, `other`, optional effort suffix).

Worker roles are `swarm workers` and `review lanes`. Panel roles are `arena runners`, `arena cross-judge pool`, `architect runners`, `review panel` and `council members`. A comma-separated list selects the engines for the comparison. Arena's Phase C picks one judge from `arena cross-judge pool`. The engines in `review panel` rerun each selected lane. The three `council members` each review the whole request on a different provider.
