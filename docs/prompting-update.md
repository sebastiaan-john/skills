# Prompting update

This revision keeps pstack as an end-to-end implementation process. It removes repeated setup and contradictory rules, updates the preference toward sparse comments, and fixes the installer and shipping procedures. Changes are limited to this repository; applying them to an active installation is a separate action.

## Review the changes in this order

1. [AGENTS.md](../AGENTS.md) and [CLAUDE.md](../CLAUDE.md) define the working agreement. Pstack implementation still includes commits, a real PR, and driving it to merge-ready, unless the user chooses another stopping point. Merging and deployment remain separate. Narrow questions are read-only.
2. [Poteto mode](../skills/poteto-mode/SKILL.md) and the [feature](../skills/poteto-mode/playbooks/feature.md), [bug-fix](../skills/poteto-mode/playbooks/bug-fix.md), and [refactoring](../skills/poteto-mode/playbooks/refactoring.md) playbooks keep the lifecycle while selecting planning and delegation based on the actual task. Mandatory principles-reading todos, verbatim plan copying, function-boundary architecture triggers, and duplicate review passes are removed.
3. [No comments](../skills/no-comments/SKILL.md), [Comment Sicko](../agents/comment-sicko.md), and [simplify](../skills/simplify/SKILL.md) now agree. Welcome concise function/class docstrings that explain useful behavior or usage beyond names and types, including for internal code. Remove narration and redundant documentation; do not document every function by habit. Shorten overlong explanations without losing useful information. Keep necessary constraints and directives until evidence supports their removal. The specialist is read-only; the editing agent applies supported findings. Comment cleanup does not automatically start architecture work.
4. [The harness guide](../skills/poteto-mode/references/harness.md) and [setup-pstack](../skills/setup-pstack/SKILL.md) keep Opus 5 as the ordinary Claude delegate default for cost control, with Fable reserved for the hardest work. Codex delegates inherit their current model unless explicitly configured otherwise. Claude retains Browserbase and avoids Claude's web/Chrome integration; Codex can use its native browser. Native agents are preferred where capable. Cross-provider comparisons report substitutions and actual resolved models when available.
5. [Shipping](../skills/poteto-mode/playbooks/shipping.md) separates Graphite from plain Git/GitHub. Plain stacks land sequentially against the intended trunk. An unchanged patch ID does not validate behavior on a changed base. Autopilot's matching instructions were updated too.
6. [The installer](../install.sh) now records ownership before pruning. [Its tests](../tests/test_install.py) run in isolated temporary directories. See README for first-upgrade behavior and staging installation.
7. [Dependencies](../skills/poteto-mode/references/dependencies.md) documents fallbacks for missing external skills, browsers, providers, and hosting. Visual options retain the user-selection checkpoint and can be delivered locally.

## Other focused changes

- `how` answers narrow questions directly and delegates only useful exploration. `why` follows relevant evidence instead of searching every source category. Search absence and reviewer agreement no longer masquerade as proof.
- `architect` distinguishes design assessment from authorized implementation. `arena` and `interrogate` remain available for deliberate comparisons and adversarial review, without assuming model consensus establishes correctness.
- `reflect` runs when requested, respects existing edit authorization, and does not create tracker items automatically. A decision log does not automatically require another cross-model transcript review.
- `unslop` retains its full original rules and mandatory use on every prose surface. The user prefers that direct, concrete writing style. Technical-writing guidance remains shorter, with detailed examples in optional references, and still applies `unslop`.
- Type guidance preserves inference and boundary validation while removing categorical claims about assertions, branded primitives, and argument shapes. Strict code review stays demanding but grounds severity in impact rather than file-length thresholds.
- Manual invocation intent for `bro` and `zero-tech-debt` now has the Codex policy as well as Claude frontmatter.
- Cleanup distinguishes untracked files from known disposable state. It no longer treats a disk-usage question as deletion authorization or force removal as the first step.
- Specialist domain references, the 21 principles, the PR watcher, orchestration storage, and their existing runtime code remain available. No runtime rewrite was needed to improve the prompting workflow.

## Guidance used

The changes emphasize clear outcomes, authorized follow-through, selective delegation, appropriate verification, and less prescriptive scaffolding. Sources: [OpenAI Astra guidance](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6-astra), [Anthropic Fable 5 guidance](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5), and [Anthropic Fable 5.1 guidance](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1).

Invocation and discovery details follow [Codex skills](https://learn.chatgpt.com/docs/build-skills) and [Claude Code skills](https://code.claude.com/docs/en/skills). These mechanisms are harness-specific. The model API's internal history handling is not something a SKILL.md can implement.

## Verification and limits

The executable change is installer ownership. Its tests exercise syncing, symlink targets, deferred pruning, preservation of unrelated skills, transfer to another installer, and invalid ownership paths in temporary directories. All three installer tests passed. A full staged install also verified all 32 skills and their supporting files, both agents, instruction links, and the ownership manifest. Shell syntax, all 34 skill/agent frontmatters, Codex metadata, and relative documentation links passed validation.

Prompt consistency is not a model benchmark. No skill workflow was invoked for this work, and no before/after model-quality or speed improvement is claimed. No live PR merge, deployment, provider configuration, or active installation was used to validate the written procedures.

Useful first task trials after review are a narrow explanation, a two-function bug fix, a nontrivial implementation delivered to a PR, a local-only change, a comment-heavy diff, and a visual-options request. Check scope, completion, comment volume, redundant agents, unnecessary pauses, and verification quality. Keep the same model and effort when comparing the old and new instructions.
