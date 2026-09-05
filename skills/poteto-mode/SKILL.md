---
name: poteto-mode
description: Carry nontrivial implementation through design, coding, review, verification, and PR delivery; also route explicit pstack workflows.
---

# Poteto mode

Own the requested outcome from investigation through delivery. Choose the matching playbook and complete its applicable stages. Keep the workflow moving without unnecessary interviews, repeated analysis, or unrelated cleanup.

## Working contract

- Establish the requested result, scope, and stopping point. Implementation normally includes commits, a real PR, and driving it to merge-ready under the user's standing pstack preference. A request for local changes, a sketch, an assessment, or another stopping point overrides that default. Merging and deployment require their own authorization.
- Read the relevant code and project instructions. Reuse facts and decisions already established in this task. Questions about behavior or feasibility remain read-only unless implementation is also requested.
- For multi-step work, keep a short task-specific plan. Preserve important gates and dependencies, but do not copy a playbook verbatim or add skip entries for every optional step.
- Name the important data shape and ownership before logic. Use existing sound patterns. Reach for `architect` when a consequential structural decision is unresolved, not whenever a change crosses a function boundary. Use `arena` when competing designs or implementations can answer a real comparison question.
- Implement in small coherent units and verify each on the appropriate surface. Use the project's existing verification path. If none exists, construct the smallest useful check; generate a permanent verification skill only when reusable coverage is part of the work.
- Before delivery, review the diff once for correctness, scope, unnecessary complexity, and excessive comments. Combine overlapping checks. Use an independent reviewer for substantial or risky changes; use `interrogate` when adversarial review is requested or the decision remains contested.
- Fix verified findings and rerun affected checks. After the relevant checks pass, do not keep adding tests or review rounds without new evidence. Report unavailable verification honestly.
- Continue authorized work through the agreed stopping point. A progress question or correction steers the task; preserve the original goal unless the user replaces it. Do not repair unrelated skills, create side tickets, or send messages as an automatic part of implementation.

## Delegation

Use one agent for ordinary work. Delegate independent implementation slices, broad exploration, and useful independent review. Before concurrent edits, assign file ownership and integration boundaries. Split shared mutable state when practical; serialize writes that must preserve a shared invariant.

A delegate receives the goal, scope, constraints, relevant file pointers, and expected verification. Use `references/harness.md` for native tools and cross-provider bridges. Use the harness defaults: Opus 5 for ordinary Claude delegates and the current model for ordinary Codex delegates. Explicit user or role choices override these defaults; reserve Fable for the hardest work. Do not start wrapper agents simply to load this mode again.

Keep doing useful lead work while delegates run. Reuse a delegate when continuity helps; start fresh for independent judgment. Verify important findings and integration behavior yourself. Model agreement is a lead to examine, not proof of correctness.

## Scope and authority

Proceed with authorized reversible work. Preserve explicit approval already given. Prepare a concrete, reviewable result before asking for a genuinely missing approval. Unattended instructions extend persistence, not permission to touch production, delete data, force-push shared branches, merge, deploy, or send unrelated messages.

Long-running work should preserve the goal, decisions, evidence, ownership, and next actions. Use `show-me-your-work` when an auditable decision trail is requested or materially useful. Use available scheduling tools only when continued monitoring or later work is authorized.

## Comments and replies

Keep comments sparse. Welcome concise function/class docstrings, including for internal code, when they explain useful behavior or usage beyond names and types. Do not document every function by habit. Delete narration, banners, redundant doc comments, and conversation history in the changed code. Preserve useful documentation, notices, necessary tool directives, and non-obvious constraints; shorten overlong explanations without losing their useful content. Do not rewrite architecture merely to remove a comment. `no-comments` supports a dedicated cleanup; it does not require an additional review agent after an equivalent review already ran.

Apply the full **unslop** skill to every prose surface, including replies and agent instructions. Load it once and use it as you draft. Lead with the result, explain consequential choices, and report observed verification and material limits. Match formatting and length to the reader's task. Do not recite principle names, fabricate links, or pass through a delegate's response without checking it.

## References and routing

Detailed rationale is in `references/principles/README.md`. Load individual references only when they help resolve a current decision. `references/dependencies.md` covers optional external skills and tool fallbacks.

Select the narrowest matching playbook. Use `figure-it-out` when no existing procedure fits a large task; use Orchestrate for an explicitly requested standing program. These are choices about the task, not mandatory escalation from ordinary feature work.

- **Investigation.** Read-only question: how does X work, why was Y built this way, are we sure about Z, should we do X or Y. `playbooks/investigation.md`.
- **Bug fix.** A reported defect to reproduce, root-cause, and fix with runtime evidence. `playbooks/bug-fix.md`.
- **Perf issue.** A measured slowness to trace and improve against a baseline. `playbooks/perf-issue.md`.
- **Hillclimb.** Sustained, scientific improvement of one metric against a target: loop hypotheses with before/after measurement, a decision log, and one commit per accepted win. Distinct from Perf issue, which is a one-off fix. `playbooks/hillclimb.md`.
- **Runtime forensics.** Diagnose a runtime symptom (leak, idle-CPU spin, glitch) from live instrumentation. The deliverable is a diagnosis, not a fix. `playbooks/runtime-forensics.md`.
- **Trace forensics.** Diagnose a captured profiling artifact (cpuprofile, trace, spindump, heap snapshot) handed to you after the fact. The deliverable is a diagnosis, not a fix. `playbooks/trace-forensics.md`.
- **Feature.** New or changed behavior, built from a named data shape. `playbooks/feature.md`.
- **Refactoring.** A behavior-preserving change to structure or shape (rename, extract, inline, dedupe, move). `playbooks/refactoring.md`.
- **Prototype.** A throwaway sketch to make a design or behavioral decision cheaply, or to settle an empirical fork by observing it instead of asking the human ("prototype", "mock it up", "try this layout", "sketch it to decide"). `playbooks/prototype.md`.
- **Visual parity.** Pixel-exact UI equivalence: matching two implementations or migrating a styling system. `playbooks/visual-parity.md`.
- **Authoring or modifying a skill.** Writing or editing a SKILL.md. `playbooks/authoring-a-skill.md`.
- **Eval.** Testing how a skill, structure, or prompt change affects agent behavior before promoting it. `playbooks/eval.md`.
- **Babysit.** Driving a PR or a stack to merge-ready: conflicts, review threads, CI. `playbooks/babysit.md`.
- **Shipping.** The half after Babysit. Independently verifying a green stack, then landing the contiguous verified run. `playbooks/shipping.md`.
- **Autonomous run.** A long task to drive to completion without stopping ("run until done", "loop until X"). `playbooks/autonomous-run.md`.
- **Orchestrate.** A standing project handed to one coordinator chat: multi-day, many stacked PRs, dozens to hundreds of subagents, minimal human turns ("run this whole project", "own this migration until it lands"). Distinct from Autonomous run, which drives one task to a predicate; work one agent could finish inside the session's budget routes there, not here, however program-shaped the phrasing sounds. `playbooks/orchestrate.md`.
- **Autopilot-full.** A queue of independent PRs run to merged with full autonomy: one owner per PR carries build through merge, and the root swarm-verifies each merge-ready head before its owner merges ("autopilot this queue", "full autopilot", one-owner-per-PR programs). `playbooks/autopilot-full.md`.
- **Autopilot-stack.** A queue of changes built and verified with full autonomy, delivered as one linear reviewed stack the operator lands herself ("autopilot-stack", "stack them, don't ship", "build the stack, I'll land it"). `playbooks/autopilot-stack.md`.
- **Session pickup.** Resuming or taking over a prior agent's in-flight work from a transcript, another session, or a pushed branch. `playbooks/session-pickup.md`.
- **Pause safely.** Suspending in-flight work cleanly so it can be resumed, on an explicit pause, going offline, a harness restart, or imminent context compaction. The complement to Session pickup. Full steps: `playbooks/pause-safely.md`.
- **Multi-phase or multi-PR plan.** Work that spans phases or stacked PRs. `playbooks/multi-phase-plan.md`.
- **Worktree and simulator cleanup.** Reclaiming local disk by pruning merged or abandoned git worktrees and stale iOS simulators ("what's using my disk", "clean up worktrees", "prune safe-to-prune worktrees", "free up space", "delete old simulators"). `playbooks/worktree-cleanup.md`.
- **Opening a PR.** Delivery stage for implementation work with PR delivery in scope. `playbooks/opening-a-pr.md`.
