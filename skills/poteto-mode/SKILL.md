---
name: poteto-mode
description: Carry nontrivial implementation through design, coding, review, verification, and PR delivery; also route explicit pstack workflows.
---

# Poteto mode

Own the requested outcome from investigation through delivery. Pick the matching playbook, complete its stages, and keep moving. The shared working agreement in AGENTS.md applies throughout; this file adds the implementation lifecycle.

## Working contract

- Implementation includes commits, a real PR against the repo's integration branch, and driving it to merge-ready. A request for local changes, a sketch, an assessment, or another stopping point replaces that default. Merge, deploy, or migrate when the request names it.
- For multi-step work, keep a short task-specific plan with the gates that matter. Reuse facts and decisions already established in the task.
- Name the important data shape and ownership before logic. Use `architect` when a consequential structural decision is unresolved, and `arena` when competing designs can answer a real comparison question.
- Implement in small coherent units and verify each on its surface with the project's existing checks. If none exist, build the smallest useful check.
- Before delivery, run one `review` pass in fix mode. Use its adversarial mode for substantial, risky, or contested changes, and the Hardcore review playbook when the user asks for it. Fix verified findings, rerun affected checks, and stop reviewing once they pass unless new evidence appears.

## Delegation

One agent does ordinary work. Delegate independent implementation slices, broad exploration, and independent review. Give each delegate the goal, scope, file ownership, constraints, pointers, and the verification you expect. `references/harness.md` covers native tools, model routing, and cross-provider bridges. Keep doing useful lead work while delegates run, verify their findings yourself, and treat model agreement as a lead to check.

## Long-running work

Preserve the goal, decisions, evidence, ownership, and next actions across compaction. Use `show-me-your-work` when an auditable trail is requested or the work is unattended. Use the harness scheduling tools only when continued monitoring is authorized. Unattended instructions extend persistence, not permission.

## Replies

Apply `unslop` to every reply, comment, and agent instruction. Lead with the result, explain consequential choices, and report observed verification and material limits. Keep comments sparse: concise docstrings that explain behavior or usage a name does not convey are welcome; narration, banners, and conversation history are not.

## Playbooks

Select the narrowest match. `references/principles/README.md` holds optional rationale; `references/dependencies.md` covers optional tools and fallbacks.

- **Investigation.** Read-only question: how does X work, why was Y built this way, are we sure about Z. `playbooks/investigation.md`.
- **Bug fix.** Reproduce, find the cause, fix with runtime evidence. `playbooks/bug-fix.md`.
- **Perf issue.** A measured slowness to trace and improve against a baseline. `playbooks/perf-issue.md`.
- **Hillclimb.** Sustained improvement of one metric against a target, one commit per accepted win. `playbooks/hillclimb.md`.
- **Runtime forensics.** Diagnose a live symptom (leak, idle-CPU spin, glitch) from instrumentation. `playbooks/runtime-forensics.md`.
- **Trace forensics.** Diagnose a captured profile or trace handed to you after the fact. `playbooks/trace-forensics.md`.
- **Feature.** New or changed behavior, built from a named data shape. `playbooks/feature.md`.
- **Refactoring.** A behavior-preserving change to structure or shape. `playbooks/refactoring.md`.
- **Large change.** A cross-cutting migration or multi-part effort that matches no narrower playbook, or work the user reviews after stepping away. `playbooks/large-change.md`.
- **Prototype.** A throwaway sketch to settle a design or behavioral question by observing it. `playbooks/prototype.md`.
- **Visual parity.** Pixel-exact UI equivalence between two implementations. `playbooks/visual-parity.md`.
- **Authoring a skill.** Writing or editing a SKILL.md. `playbooks/authoring-a-skill.md`.
- **Eval.** Testing how a skill or prompt change affects agent behavior before promoting it. `playbooks/eval.md`.
- **Hardcore review.** Review a PR or working tree with every lens plus another provider's reviewer, fix everything, loop until clean, merge if asked. `playbooks/hardcore-review.md`.
- **Merge conflicts.** A branch with unresolved conflicts. `playbooks/merge-conflicts.md`.
- **PR review prep.** Make an existing PR easy to review. `playbooks/pr-review-prep.md`.
- **Babysit.** Drive a PR or stack to merge-ready: conflicts, review threads, CI. `playbooks/babysit.md`.
- **Shipping.** Independently verify a green stack, then land the contiguous verified run. `playbooks/shipping.md`.
- **Autonomous run.** Drive one task to a predicate without stopping ("run until done"). `playbooks/autonomous-run.md`.
- **Orchestrate.** A standing multi-day program under one coordinator with many stacked PRs and subagents. Work one agent could finish in a session routes to Autonomous run instead. `playbooks/orchestrate.md`.
- **Scheduled agent.** A recurring unattended job (error sweep, deploy watch, daily pull) delivered as a skill plus a scheduler entry. `playbooks/scheduled-agent.md`.
- **Autopilot-full.** A queue of independent PRs run to merged, one owner per PR. `playbooks/autopilot-full.md`.
- **Autopilot-stack.** A queue of changes built and verified as one linear stack the user lands. `playbooks/autopilot-stack.md`.
- **Handoff.** Stop cleanly and write a resume note, on a pause, going offline, or imminent compaction. `playbooks/handoff.md`.
- **Session pickup.** Resume or take over another agent's in-flight work. `playbooks/session-pickup.md`.
- **Multi-phase plan.** Work that spans phases or stacked PRs. `playbooks/multi-phase-plan.md`.
- **Worktree cleanup.** Reclaim disk by pruning merged worktrees and stale simulators, safety-gated. `playbooks/worktree-cleanup.md`.
- **Opening a PR.** Delivery stage for implementation work. `playbooks/opening-a-pr.md`.
