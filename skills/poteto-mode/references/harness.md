# Delegation guide

Use the tools the current harness exposes. Claude Code and Codex both have native agents; tool names and model override schemas vary by version, so read the tool contract rather than assuming.

## Model routing

The lead runs the strongest model (Fable 5.1 in Claude Code, GPT-6 Astra in Codex) and does coupled work itself. Anthropic's measurements show delegation pays only for fan-out: independent slices, broad exploration, or work larger than one context window. For one chain of work, the lead at lower effort beats an orchestrator every time.

When work does fan out, workers run a cheaper model and the lead plans, reviews each diff, and verifies:

| Harness | Lead | Fan-out worker | How to select |
|---|---|---|---|
| Claude Code | Fable 5.1 | Sonnet 5.5 for exploration and bounded slices; Opus 5.5 when a slice needs stronger judgment | `model: "sonnet"` or `model: "opus"` on the Agent call |
| Codex | GPT-6 Astra | GPT-6 Luna for exploration and bounded slices; GPT-6 Sol when a slice needs stronger judgment | `agents.default_subagent_model` in `~/.codex/config.toml` selects Luna; `-m gpt-6-sol` on `codex exec` or a role override selects Sol |

Per token, Opus 5.5 costs 40% of Fable and Sonnet 5.5 costs 20%, and both are below Fable on cache reads too (per Anthropic's pricing page), so pick by the judgment the slice needs rather than by prefix length. Under Astra, Sol costs 20% and Luna 1%. Use the lead's own model for a worker only when the slice needs its judgment and the lead will not recheck the result: cross-cutting design, subtle concurrency, or the final verdict of a panel.

Role overrides live in `~/.agents/pstack-models.md`, one line per role. Read it only when selecting a delegate. Engine notation:

- `claude:<model>` or `codex:<model>`: a model the provider's tool or CLI accepts.
- `inherit`: the parent's model, with no override. Under a Fable or Astra parent this is the expensive choice; use it for judgment, not for typing.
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

Claude, read-only, on a fan-out worker model:

```bash
cat <<'PROMPT' | claude -p --model sonnet --tools "Read,Grep,Glob" --add-dir ~/.agents/skills --no-session-persistence "Answer the task from stdin. Do not modify files."
<bounded question, scope, evidence pointers, return format>
PROMPT
```

For implementation, use the existing permission policy and the authorized file scope. Do not bypass permission checks to recover from an error.

## Isolation

Parallel implementation slices that write to the same repository each need their own checkout. In Claude Code, pass `isolation: "worktree"` on the Agent call for a local git worktree, or `isolation: "remote"` to run the slice on a cloud machine. Remote isolation also suits a slice that must run the app, since it cannot collide with the user's dev servers on shared ports; give it its own backend deployment too. Tell a worktree slice which branch or commit to start from, since the worktree may branch from the default branch rather than the lead's integration branch or uncommitted work. When remote isolation is unavailable, use a worktree. Delegates that neither write nor launch the app need no isolation.

## Background and scheduling

Use the harness's background facility and track the process or session and its output path. A detached shell process does not survive the host exiting. Scheduled work uses the harness's scheduling tools and the user's stopping condition.

In Claude Code, a command that exits when the awaited event happens is the wake mechanism: run it with `Bash` `run_in_background` and the harness wakes you once on exit. `watch-pr` works this way in single-PR and `--stack` mode, where it exits with the verdict. In `--queued-stack` mode `QUEUE`, `STATUS` (every sweep), `RETRY`, `WAITING`, and `ADVANCE` are progress lines, not exits, so run it under `Monitor`, where each output line is an event; `STATUS`, `RETRY`, and `WAITING` on pending checks need no action; set `timeout_ms` to its 30-minute maximum, rearm on expiry, and stop the monitor when the babysit ends. Under `/loop`, a `ScheduleWakeup` of 1200 seconds or more is the fallback heartbeat in case the watcher hangs, not the primary wake. A background command or monitor has a maximum lifetime (30 minutes by default for background Bash, raised with `timeout`); a watcher that dies without a verdict gets rearmed. In Codex, use its automations or keep the watcher running in the session.

## Agents

`poteto-agent` is the wrapper for a substantial implementation slice that needs the shared pstack contract; a bounded helper does not need it. Use the installed agent type when the harness exposes it, otherwise pass the definition as task context with matching permissions.

The lead checks important findings and integrated behavior and owns final delivery unless assigned otherwise. A delegate reports changed files, observed checks, remaining limits, and the revision. Its self-report is not proof, and parent and child must not run competing PR loops.
