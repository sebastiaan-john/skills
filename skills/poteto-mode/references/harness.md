# Delegation guide

Use the tools the current harness exposes. Claude Code, Codex, and T3 Code all have native agents; tool names and model override schemas vary by version, so read the tool contract rather than assuming.

## Model routing

The lead runs the strongest model (Fable 5.1 in Claude Code, GPT-6 Astra in Codex, the thread's own model in T3 Code) and does coupled work itself. Anthropic's measurements show delegation pays only for fan-out: independent slices, broad exploration, or work larger than one context window. For one chain of work, the lead at lower effort beats an orchestrator every time.

When work does fan out, workers run a cheaper model and the lead plans, reviews each diff, and verifies:

| Harness | Lead | Fan-out worker | How to select |
|---|---|---|---|
| Claude Code | Fable 5.1 | Sonnet 5.5 for exploration and bounded slices; Opus 5.5 when a slice needs stronger judgment | `model: "sonnet"` or `model: "opus"` on the Agent call, `effort` for the reasoning level |
| Codex | GPT-6 Astra | GPT-6 Luna for exploration and bounded slices; GPT-6 Sol when a slice needs stronger judgment | `agents.default_subagent_model` in `~/.codex/config.toml` selects Luna; `-m gpt-6-sol` on `codex exec` or a role override selects Sol |
| T3 Code | the thread's model | the same ladder, on any provider instance T3 has configured | `target: {providerInstanceId, model, options}` on `delegate_task`, from `orchestrator_capabilities` |

Per token, Opus 5.5 costs 40% of Fable and Sonnet 5.5 costs 20%, and both are below Fable on cache reads too (per Anthropic's pricing page), so pick by the judgment the slice needs rather than by prefix length. Under Astra, Sol costs 20% and Luna 1%. Use the lead's own model for a worker only when the slice needs its judgment and the lead will not recheck the result: cross-cutting design, subtle concurrency, or the final verdict of a panel.

Role overrides live in `~/.agents/pstack-models.md`, one line per role. Read it only when selecting a delegate. Engine notation:

- `claude:<model>` or `codex:<model>`: a model the provider's tool or CLI accepts.
- `inherit`: the parent's model, with no override. Under a Fable or Astra parent this is the expensive choice; use it for judgment, not for typing.
- `claude:default` or `codex:default`: the CLI's configured default, with no model flag.
- An optional effort suffix, `claude:opus(high)` or `codex:gpt-6-sol(xhigh)`, sets the reasoning level: `effort` on the Claude Code Agent call, `-c model_reasoning_effort=<level>` on `codex exec`, and `target.options: {effort: "<level>"}` in T3 when `orchestrator_capabilities` advertises that option for the model. Without a suffix the harness default applies.

In T3 Code an engine resolves to a provider instance that `orchestrator_capabilities` lists with `canRunChildTask`: `claude:` to the Claude Agent instance, `codex:` to the Codex instance. Call `orchestrator_capabilities` before choosing any path; T3 ships built-in instances that do not appear in its settings file, so never assume an engine is missing. Only when no listed instance serves the engine, use the CLI bridge below or continue with what is configured and say so.

Report the resolved model when the harness returns it. In a cross-model panel, avoid duplicate resolved models unless repeated attempts were requested. When an engine is unavailable, continue with what is available and say so; a same-model fallback is not cross-model validation.

## Native agents first

Prefer native delegates when they support the provider, model, and tools the slice needs. Give read-only work the narrowest permissions that still allow the evidence reads. Run independent work concurrently and keep doing lead work. Reuse a delegate for follow-up; start fresh for independent judgment.

Every brief stands alone, because a delegate sees only the brief and cannot ask you a question. Size it to the unit: a one-command slice gets a paragraph, a real slice gets every field.

```
GOAL        one sentence, the outcome, executable by a stranger with no chat access
SCOPE       paths this slice may write; paths it may not; its own worktree or branch
CONTEXT     pointers to files and PRs; upstream reports pasted in full when it depends on them
ACCEPTANCE  checkable criteria, one per line
VERIFY      exact commands or the UI path, plus known gotchas
TIMEBOX     rough cap; on expiry return partial findings and stop
FORBIDDEN   no rebase, no force-push, no fixes outside scope, plus slice-specific bans
REPORT      status, branch, head SHA, PRs, what you actually ran, deviations, follow-ups
```

A follow-up round, fix round, or retry is a fresh delegate with consolidated scope: the original brief, every later directive, and the prior report. Resume an existing delegate only when the new work needs state that lives in it and is costly to move, such as a running process or uncommitted changes.

## CLI bridges

Use a CLI only after the native harness has shown it cannot run the requested provider or capability: the Agent tool's model list in Claude Code, `orchestrator_capabilities` in T3 Code. A bridged run is invisible to the harness, so it cannot be watched or cancelled there, it runs in the CLI's own sandbox, and its report lands only in a file. Check installed help and supported model options first. Send the prompt as data through stdin or a file, never interpolated into shell.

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

Parallel implementation slices that write to the same repository each need their own checkout. In Claude Code, pass `isolation: "worktree"` on the Agent call for a local git worktree, or `isolation: "remote"` to run the slice on a cloud machine. Remote isolation also suits a slice that must run the app, since it cannot collide with the user's dev servers on shared ports; give it its own backend deployment too. Tell a worktree slice which branch or commit to start from, since the worktree may branch from the default branch rather than the lead's integration branch or uncommitted work. When remote isolation is unavailable, use a worktree. Delegates that neither write nor launch the app need no isolation. T3 Code binds worktrees at thread launch, below.

## Background and scheduling

Use the harness's background facility and track the process or session and its output path. A detached shell process does not survive the host exiting. Scheduled work uses the harness's scheduling tools and the user's stopping condition.

In Claude Code, a command that exits when the awaited event happens is the wake mechanism: run it with `Bash` `run_in_background` and the harness wakes you once on exit. `watch-pr` works this way in single-PR and `--stack` mode, where it exits with the verdict. In `--queued-stack` mode `QUEUE`, `STATUS` (every sweep), `RETRY`, `WAITING`, and `ADVANCE` are progress lines, not exits, so run it under `Monitor`, where each output line is an event; `STATUS`, `RETRY`, and `WAITING` on pending checks need no action; set `timeout_ms` to its 30-minute maximum, rearm on expiry, and stop the monitor when the babysit ends. Under `/loop`, a `ScheduleWakeup` of 1200 seconds or more is the fallback heartbeat in case the watcher hangs, not the primary wake. A background command or monitor has a maximum lifetime (30 minutes by default for background Bash, raised with `timeout`); a watcher that dies without a verdict gets rearmed. In Codex, use its automations or keep the watcher running in the session. In T3 Code, the app watches and schedules, below.

## T3 Code

T3 Code runs the lead through a provider (Claude Agent SDK, Codex, Grok, and others) and injects its own `t3-code` MCP server. Tool names may carry the `mcp__t3-code__` prefix. Verified against the t3code source of 2026-10-07; T3's injected instructions restate most of this, so follow them when they differ.

- **Delegation.** `delegate_task` runs one child agent that sees only the brief, never parent history. Pick `target` from `orchestrator_capabilities`, which lists each provider instance, its models, per-model options such as `effort`, and whether it can run a child. `role` is one of implementation, research, review, design, test, general. `mode` defaults to `async`, and the child's completion wakes the parent thread, so end the turn instead of polling; `task_status` is for a result needed mid-turn and `task_cancel` stops a child. Use native Claude or Codex subagents only when they support the chosen model; T3's own instruction prefers `delegate_task` for anything else, including same-provider work.
- **Rounds.** A review or fix round is a new `delegate_task` with the consolidated brief and a distinct `clientRequestId`. Never continue a child through `t3_thread_send`; its thread is storage, not a conversation.
- **Isolation.** `delegate_task` has no workspace option, so children share the parent's checkout. A worker that must write in its own worktree is a top-level thread: `t3_thread_launch` with `workspaceStrategy` `{type: "worktree", baseRef, branch, startFromOrigin}` or `{type: "existing_worktree", worktreePath}`. Omitting the strategy means the project root, not the caller's worktree, and uncommitted changes are not copied. T3 wants thread launches only when the user asked for separate threads, so for parallel writers either partition paths inside one checkout or tell the user the work runs as separate threads. Asking an agent to run `git worktree add` itself does not update T3's binding.
- **PR watching.** `watch_pull_request` replaces `watch-pr`, `Monitor`, and `/loop`. T3 reads the PR every two minutes and wakes the thread when a check fails, the required checks pass, someone else comments or reviews, or the branch conflicts. Only comments posted after the call wake you, so triage existing ones first, then end the turn. A wake is news, not a merge decision. A child cannot watch; the parent owns the PR. Call `unwatch_pull_request` before handing the thread back. `link_pull_request` registers a PR opened through `gh`; `list_thread_pull_requests` returns a stack bottom to top.
- **Scheduling.** `schedule_task` replaces `CronCreate`: `{type: "interval", everyMs}`, `{type: "fixed_time", timeOfDay, weekdays}`, or `{type: "webhook"}` with a signed GitHub payload through `request_secret`. Runs post into the scheduling thread by default. Report the returned next run. Delete the task when the stopping condition is met.
- **Memory.** `t3_thread_search` and `t3_thread_read` replace transcript mining for `recall` and session pickup, scoped to the current project.
- **Browser.** When `preview_*` tools are present they are the browser, per the Browser section in CLAUDE.md. `preview_snapshot` and `preview_recording_start` produce the evidence.
- **Skills.** T3's Claude provider reads `~/.claude/skills` and `.claude/skills`, not `~/.agents/skills`; the installer's symlinks cover this.

## Agents

`poteto-agent` is the wrapper for a substantial implementation slice that needs the shared pstack contract; a bounded helper does not need it. Use the installed agent type when the harness exposes it, otherwise pass the definition as task context with matching permissions.

The lead checks important findings and integrated behavior and owns final delivery unless assigned otherwise. A delegate reports changed files, observed checks, remaining limits, and the revision. Its self-report is not proof, and parent and child must not run competing PR loops.
