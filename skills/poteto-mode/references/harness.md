# Delegation guide

Use the capabilities actually exposed by the current harness. Claude Code and Codex can both have native agents; tool names and model override schemas vary by version. Inspect the available tool contract rather than identifying the harness by the absence of one tool.

## Roles and engines

Read `~/.agents/pstack-models.md` only when selecting a delegate. Explicit user and configured role choices override defaults. Ordinary Claude Code delegates use `claude:opus` (Opus 5) for cost control, with `model: "opus"` on native calls. Ordinary Codex delegates inherit the current model. An unconfigured Claude slot in a cross-provider panel also uses Opus, not the Claude CLI default, which may be Fable. Reserve Fable for explicitly chosen roles or the hardest design, verification, and judgment tasks. Panel roles use the requested number of reviewers/candidates; without a number, start with two independent attempts and use another provider when available.

Supported engine notation:

- `inherit` (or `auto`): an explicit choice of the parent's current model, with no override. This is not the default for ordinary Claude delegates when the parent is Fable.
- `claude:<model>` or `codex:<model>`: a model accepted by that provider's current tool or CLI.
- `claude:default` or `codex:default`: that CLI's configured default; omit the CLI's model flag. This is an explicit routing value, not a literal model ID or the ordinary Claude delegate default.

Resolve aliases and report the actual model when available. Do not invent an exact version when the provider only returns an alias. For cross-model panels, avoid duplicate resolved models unless repeated attempts were requested. If an engine is unavailable, continue useful work with available delegates or the lead, and state the substitution. A same-model fallback is not cross-model validation.

## Native agents first

Prefer native delegates when they support the assigned provider/model and needed tools. Pass model overrides only in the format that tool accepts. For read-only work, use the narrowest supported permissions that still allow the required evidence reads. A tool allowlist is not interchangeable with a sandbox policy.

Assign a bounded question or implementation slice, file ownership, constraints, relevant pointers, and acceptance criteria. Run independent work concurrently and keep doing useful lead work. Reuse a relevant agent for follow-up; start fresh when independent judgment or a different scope matters. Follow the native lifecycle for waiting, steering, and cancellation rather than launching duplicate work after a slow response.

## CLI bridges

Use a CLI when the native harness cannot run the requested provider or capability. Check installed help and supported model options before relying on a template. Send the prompt as data through stdin or a file, not interpolated shell code.

Codex read-only template:

```bash
cat <<'PROMPT' | codex exec --ephemeral -s read-only -C "$PWD" -
<bounded question, scope, evidence pointers, return format>
PROMPT
```

For an explicitly assigned implementation slice, select `-s workspace-write`. Add `-m <model>` only for an explicit resolved model, not `inherit` or `default`.

Claude read-only workspace template for the ordinary Opus default:

```bash
cat <<'PROMPT' | claude -p --model opus --tools "Read,Grep,Glob" --no-session-persistence "Answer the task from stdin. Do not modify files."
<bounded question, scope, evidence pointers, return format>
PROMPT
```

Replace `--model opus` for an explicit supported model choice. Omit the flag only when `claude:default` is deliberately selected. For evidence outside the workspace, choose the necessary read tools according to the installed CLI instead of dropping all restrictions. For implementation, use the existing configured permission policy and the authorized file scope. Do not bypass permission checks or broaden access to recover from an error.

## Background

Use the harness's background command facility when available. Track the process/session and output path so completion and cancellation are observable. A detached shell process does not guarantee continuation after the host exits. Scheduled or recurring work uses the harness's actual scheduling tools and the user's requested stopping condition.

## Agents

`poteto-agent` is useful for a substantial implementation slice that needs the shared pstack contract. A bounded helper does not need the full wrapper. `Comment Sicko` is a read-only specialist for a dedicated comment audit. Use the installed agent type only if exposed; otherwise pass the relevant definition as task context with matching permissions.

The lead checks important findings and integrated behavior and owns final delivery unless assigned otherwise. Delegate output names changed files, observed checks, remaining limits, and the revision where relevant. Do not forward a self-report as proof or run competing parent/child PR loops.
