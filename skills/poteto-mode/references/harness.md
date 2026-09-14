# Delegation guide

Use the tools the current harness exposes. Claude Code and Codex both have native agents; tool names and model override schemas vary by version, so read the tool contract rather than assuming.

## Model routing

The lead runs the strongest model (Fable 5.1 in Claude Code, GPT-6 Astra in Codex). Delegates run the cheaper model of the same family unless a role says otherwise:

| Harness | Lead | Ordinary delegate | How to select |
|---|---|---|---|
| Claude Code | Fable 5.1 | Opus 5 | `model: "opus"` on the Agent call |
| Codex | GPT-6 Astra | GPT-5.6 Luna | `agents.default_subagent_model` in `~/.codex/config.toml` |

The lead plans, reviews the delegate's diff, and verifies. Reserve the lead's model for a delegate only when the slice needs its judgment: cross-cutting design, subtle concurrency, or a review whose verdict the lead will not recheck.

Role overrides live in `~/.agents/pstack-models.md`, one line per role. Read it only when selecting a delegate. Engine notation:

- `claude:<model>` or `codex:<model>`: a model the provider's tool or CLI accepts.
- `inherit`: the parent's model, with no override. Under a Fable or Astra parent this is the expensive choice.
- `claude:default` or `codex:default`: the CLI's configured default, with no model flag.

Report the resolved model when the harness returns it. In a cross-model panel, avoid duplicate resolved models unless repeated attempts were requested. When an engine is unavailable, continue with what is available and say so; a same-model fallback is not cross-model validation.

## Native agents first

Prefer native delegates when they support the provider, model, and tools the slice needs. Give read-only work the narrowest permissions that still allow the evidence reads. Assign a bounded question or implementation slice, file ownership, constraints, pointers, and acceptance criteria. Run independent work concurrently and keep doing lead work. Reuse a delegate for follow-up; start fresh for independent judgment.

## CLI bridges

Use a CLI when the native harness cannot run the requested provider or capability. Check installed help and supported model options first. Send the prompt as data through stdin or a file, never interpolated into shell.

Codex, read-only:

```bash
cat <<'PROMPT' | codex exec --ephemeral -s read-only -C "$PWD" -
<bounded question, scope, evidence pointers, return format>
PROMPT
```

Use `-s workspace-write` for an assigned implementation slice and `-m <model>` for an explicit model.

Claude, read-only, on the ordinary delegate model:

```bash
cat <<'PROMPT' | claude -p --model opus --tools "Read,Grep,Glob" --no-session-persistence "Answer the task from stdin. Do not modify files."
<bounded question, scope, evidence pointers, return format>
PROMPT
```

For implementation, use the existing permission policy and the authorized file scope. Do not bypass permission checks to recover from an error.

## Background and scheduling

Use the harness's background facility and track the process or session and its output path. A detached shell process does not survive the host exiting. Scheduled work uses the harness's scheduling tools and the user's stopping condition.

## Agents

`poteto-agent` is the wrapper for a substantial implementation slice that needs the shared pstack contract; a bounded helper does not need it. Use the installed agent type when the harness exposes it, otherwise pass the definition as task context with matching permissions.

The lead checks important findings and integrated behavior and owns final delivery unless assigned otherwise. A delegate reports changed files, observed checks, remaining limits, and the revision. Its self-report is not proof, and parent and child must not run competing PR loops.
