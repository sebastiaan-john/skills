---
name: setup-pstack
description: Configure or update pstack's optional per-role model choices for the current harness and available providers.
---

# Setup pstack

Maintain `~/.agents/pstack-models.md` when the user asks to configure model routing. The workflow works without this file. See `../poteto-mode/references/harness.md` for engine notation and execution.

1. Read the existing role choices, if present, and the user's requested changes. Preserve unrelated choices and comments. Use Opus 5 for ordinary Claude delegates and inheritance for ordinary Codex delegates. Do not generate `inherit` overrides that accidentally make ordinary Claude work use an expensive Fable parent. Preserve intentional role choices unless the user asks to change them.
2. Inspect available native tools and CLI help. Executable presence proves installation, not authentication, model availability, or native Agent compatibility. A configured model name is a candidate to validate, not confirmed access.
3. For a requested new provider/model, use supported model discovery where available. If needed, run a bounded read-only request with no workspace writes to establish actual access, and report the resolved model or the alias returned. Do not launch an expensive panel just to configure it. If access cannot be established, retain the working choice and identify the unresolved entry; do not retry with broader permissions.
4. Apply explicit requested choices without another confirmation round. If the user asks for recommendations, show the meaningful alternatives and ask only for preferences that affect the configuration. Keep the current effort initially; change it when task results justify the cost or quality tradeoff.
5. Write the selected role lines, then read the file back and confirm it matches the choices. Report what changed and any unverified entry. Do not install providers, modify authentication, or create a verification skill as an unrelated follow-up.

The shared config should contain deliberate overrides, not a full copy of defaults. With no override, the harness guide selects Opus 5 for Claude delegates and the current model for Codex delegates. A role line such as `feature, refactoring: claude:opus` explicitly selects Claude Opus from either harness; `feature, refactoring: inherit` explicitly selects the parent model, including Fable when that is the parent. Explain this distinction when configuring cost-sensitive roles.

Panel roles are `how critics`, `arena runners`, `arena cross-judge pool`, `architect runners`, and `interrogate reviewers`. A comma-separated list selects the engines for the requested comparison. `claude:default` and `codex:default` explicitly use the CLI's current configuration and may select a more expensive model than Opus; explicit model IDs select a validated version. `arena cross-judge pool` supplies options for one judge, not one judge per entry. Without a configured panel, the harness guide supplies the bounded default.
