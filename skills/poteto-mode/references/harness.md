# Delegation guide

Use the tools the current harness injects, and treat its own instructions as the contract for delegation, isolation, PR watching, and scheduling. Those tools change with every T3 nightly; a schema restated here goes stale within days and then contradicts the harness, which is how worktree isolation went wrong on 2026-10-20. Nothing in this file names a tool argument.

## Model routing

The lead is whatever model the session was started on. It does coupled work itself; Anthropic's measurements show delegation pays only for fan-out: independent slices, broad exploration, or work larger than one context window. For one chain of work, the lead at lower effort beats an orchestrator every time.

When work does fan out, workers run Opus 5.5 under a Claude lead and GPT-6.1 Sol under a Codex lead, and the lead plans, reviews each diff, and verifies. Fable 5.1 and GPT-6 Astra are reserved for the one seat that gives a final verdict and is not rechecked, such as the arena cross-judge; use them as a worker nowhere else.

Role choices live in `~/.agents/pstack-models.md` (installed from the skills repo), one line per role. Read it only when selecting a delegate. Engine notation:

- `claude:<model>` or `codex:<model>`: the provider and a model it lists.
- `inherit`: the parent's model, with no override.
- An optional effort suffix, `claude:opus(high)` or `codex:gpt-6.1-sol(xhigh)`, sets the reasoning level when the harness exposes one for that model. Without a suffix the harness default applies.

Start each spawn from the role's line, then size the effort to the job: one step up for the hardest or subtlest work, one or two down for routine slices such as a mechanical edit or a file search. Change only the effort, never the family the role names, so a panel stays diverse.

Resolve an engine through the harness's capability listing before choosing a path: `claude:` to its Claude provider, `codex:` to its Codex provider, the model matched against what the listing shows. T3 ships built-in provider instances that do not appear in its settings file, so never assume an engine is missing. When no listed provider serves the engine, continue with what is available and say so; a same-model fallback is not cross-model validation. Report the resolved model when the harness returns it, and avoid duplicate resolved models in a cross-model panel unless repeated attempts were requested.

## Native delegation

Prefer the harness's own delegate for every child, including same-provider work; use a provider's native subagent only when the harness says it supports the chosen model. Give read-only work the narrowest permissions that still allow the evidence reads. Run independent work concurrently and keep doing lead work. Reuse a delegate for follow-up; start fresh for independent judgment.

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

## Isolation

A delegate that neither writes nor launches the app needs no isolation. Parallel writers either partition paths inside the lead's checkout or each get a separate checkout through the harness's own isolation option on its delegate call. In T3 that option puts the checkout in T3's worktree directory and T3 removes it afterwards. Never use the Claude Agent tool's worktree isolation inside T3: it creates checkouts under the repository's `.claude/worktrees` that T3 neither tracks nor removes, and each one then builds its own simulator and DerivedData on the system disk. Asking a delegate to run `git worktree add` or `cd` does not update T3's binding either. Tell a worktree delegate which commit it starts from; uncommitted edits are not copied. Top-level threads are for when the user asks for separate threads, not for parallel delegation.

## Watching and scheduling

Arm the harness's PR watcher or scheduler and end the turn; the wake is the harness's job, and a wake is news, not a decision. The `watch-pr` script in this skill is for a harness without a PR watcher. A detached shell process does not survive the host exiting, and a shell job never guarantees a later wakeup.

## Agents

`poteto-agent` is the wrapper for a substantial implementation slice that needs the shared pstack contract; a bounded helper does not need it. Use the installed agent type when the harness exposes it, otherwise pass the definition as task context with matching permissions.

The lead checks important findings and integrated behavior and owns final delivery unless assigned otherwise. A delegate reports changed files, observed checks, remaining limits, and the revision. Its self-report is not proof, and parent and child must not run competing PR loops.
