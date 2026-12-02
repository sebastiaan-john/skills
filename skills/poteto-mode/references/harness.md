# Delegation guide

This stack runs in T3 Code, under its Claude, Codex, or Antigravity provider. T3's own orchestration instructions are the contract for delegation, isolation, PR watching, and scheduling. Those tools change with every T3 nightly, so this file names no tool argument.

## Model routing

The lead is whatever model the session was started on. It does coupled work itself and delegates only fan-out: independent slices, broad exploration, or work larger than one context window. For one chain of work, the lead at lower effort beats an orchestrator.

When work does fan out, workers run Opus 5.5 under a Claude lead, GPT-6.2 Sol under a Codex lead, and Gemini 4 Neon under an Antigravity lead, while the lead plans, reviews each diff, and verifies. Fable 5.2 and GPT-6.2 Astra are reserved for the one seat that gives a final verdict and is not rechecked, such as the arena cross-judge; use them as a worker nowhere else.

Role choices live in `~/.agents/pstack-models.md` (installed from the skills repo), one line per role. Read it only when selecting a delegate. Engine notation:

- `claude:<model>`, `codex:<model>`, or `antigravity:<model>`: the provider and a model it lists.
- `inherit`: the parent's model, with no override.
- `other`: the provider the lead is not on, GPT-6.2 Sol under a Claude lead and Opus 5.5 under a Codex or Antigravity lead.
- An optional effort suffix, `claude:opus(high)`, `codex:gpt-6.2-sol(xhigh)`, or `antigravity:gemini-4-neon(high)`, sets the reasoning level (`effort` under Claude, `reasoningEffort` under Codex, `thought_level` under Antigravity) when the harness exposes one for that model. Without a suffix the harness default applies.

Start each spawn from the role's line, then size the effort to the job: one step up for the hardest or subtlest work, one or two down for routine slices such as a mechanical edit or a file search. Change only the effort, never the family the role names, so a panel stays diverse.

Resolve an engine through the harness's capability listing before choosing a path: `claude:` to its Claude provider, `codex:` to its Codex provider, `antigravity:` to its Antigravity provider, the model matched against what the listing shows. T3 ships built-in provider instances that do not appear in its settings file, so never assume an engine is missing. When no listed provider serves the engine, say so and substitute another model only when the user agrees, as T3 requires. Report the resolved model when the harness returns it, and avoid duplicate resolved models in a cross-model panel unless repeated attempts were requested.

## Native delegation

Choose between a native subagent and T3's `delegate_task` as T3's instructions say: another provider's model always goes through `delegate_task`. Start every subagent with a fresh context window rather than forking the parent conversation. Give read-only work the narrowest permissions that still allow the evidence reads. Run independent work concurrently and keep doing lead work.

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

A delegate that neither writes nor launches the app needs no isolation. Parallel writers either partition paths inside the lead's checkout or each get a separate checkout through the harness's own isolation option on its delegate call. In T3 that option puts the checkout in T3's worktree directory and T3 removes it afterwards. Never use the Claude Agent tool's worktree isolation inside T3: it creates checkouts under the repository's `.claude/worktrees` that T3 neither tracks nor removes. Asking a delegate to run `git worktree add` or `cd` does not update T3's binding either. Tell a worktree delegate which commit it starts from; uncommitted edits are not copied. Top-level threads are for when the user asks for separate threads, not for parallel delegation.

## Watching and scheduling

Arm T3's PR watcher, background wait, or scheduled task and end the turn; the wake is T3's job, and a wake is news, not a decision. After each PR wake, classify readiness with `../scripts/watch-pr/watch-pr --pr <n> --once` (Babysit has the stack form): T3 reports that something changed, the script reports whether the PR is ready and what blocks it. Pass `--once` or `--status-only` every time; without either, the script polls, which T3 forbids. When a scheduled task or watch has done its job, delete or unwatch it.

## Agents

`poteto-agent` is the wrapper for a substantial implementation slice that needs the shared pstack contract; a bounded helper does not need it. Use the installed agent type when the spawning tool can select it; otherwise, including any `delegate_task` child, pass the definition as task context with matching permissions.

The lead checks important findings and integrated behavior and owns final delivery unless assigned otherwise. Parent and child never run competing PR loops.
