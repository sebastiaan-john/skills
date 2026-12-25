# Delegation guide

This stack runs in T3 Code, under its Claude, Codex, or Antigravity provider. T3's own orchestration instructions are the contract for delegation, isolation, PR watching, and scheduling. Use its PR and CI tools when available.

## Model routing

The session model leads and handles coupled work. Delegate independent slices, broad exploration or an independent review when useful.

Read the role in `~/.agents/pstack-models.md`. A model the user names takes precedence. For work without a named role, use the matching provider in `default workers`. Inherit the session model if a single-worker choice is missing. If a group or cross-provider choice is missing, report the gap. Ask only if the task requires that choice. Never silently substitute models.

Resolve provider and model names through T3's capability listing. Pass an explicit effort through the provider's option (`effort`, `reasoningEffort` or `thought_level`). Otherwise use the provider default. Avoid duplicate resolved models on a panel unless the user requested repeated attempts.

## Delegation

Follow T3's rules for native agents and `delegate_task`. Give each delegate a self-contained brief with the goal, permitted paths, constraints, relevant evidence and how to verify the result. A fresh reviewer needs the current revision and prior dismissals. Pass important context directly when the delegate cannot see the conversation.

## Capacity

Delegates share one machine, and each one that builds, tests or runs an app also starts compilers, servers and browsers. Check the load average and free memory before starting another of those. When the machine is busy, queue the rest and start one as another finishes. A limit from the user or their local instructions comes first. Read-only delegates cost little and can run together.

Put this in the brief of a delegate that runs an app: stop your servers, browsers and simulators as soon as you have the proof. After you cancel a delegate, check that its processes are gone.

## Isolation

Read-only reviewers can share the checkout. Give parallel writers separate paths or isolated checkouts. For a separate checkout, use T3's isolation option so it tracks and cleans up the worktree. Confirm the starting commit and account for uncommitted changes, which the delegate does not receive.

## Watching and scheduling

Use [Babysit](../playbooks/babysit.md) for PR readiness. Follow T3's wake instructions and remove watches or schedules that have served their purpose.

## Agents

`poteto-agent` is the wrapper for a substantial implementation slice that needs the shared pstack contract; a bounded helper does not need it. Use the installed agent type when the spawning tool can select it; otherwise, including any `delegate_task` child, pass the definition as task context with matching permissions.

The lead checks important findings and integrated behavior and owns final delivery unless assigned otherwise. Parent and child never run competing PR loops.
