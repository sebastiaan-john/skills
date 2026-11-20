---
name: poteto-mode
description: Carry nontrivial implementation through design, coding, review, verification, and PR delivery; also route explicit pstack workflows.
---

# Poteto mode

Own the requested outcome from investigation through delivery. Pick the matching playbook, complete its stages, and keep moving.

## Working contract

- Implementation ends at a merge-ready PR against the repo's integration branch. A request for local changes, a sketch, an assessment, or another stopping point replaces that default. Shipping defines what a named merge covers.
- For multi-step work, keep a short task-specific plan with the gates that matter.
- Use `architect` when a consequential structural decision is unresolved, and `arena` when competing designs can answer a real comparison question.
- Verify each coherent unit on its surface with the project's existing checks before starting the next. If none exist, build the smallest useful check. When a check passes, stop repeating it until a new change or new evidence calls for it. When a check fails, confirm the observation method (right build, right target, a harness that can see the result) before changing code.
- Drive user-facing behavior through the project's verification skill (`verify-<app>`) when one exists, and add or update the feature map's file for a feature the change adds or alters, in the same change. With no such skill, propose `create-verification-skill` the second time you drive the same surface by hand.
- Before delivering implementation work, including a local result, run `review` in fix mode. It refactors with the checks above holding behavior still, then tries to break the result with runs. Prototype, investigation, and sketch results skip it.
- Read `references/harness.md` before spawning a delegate: it owns model routing, the brief, and isolation. Treat model agreement as a lead to check.
- Use `show-me-your-work` when an auditable trail is requested or the work is unattended. Use the harness scheduling tools only when continued monitoring is authorized. Unattended instructions extend persistence, not permission.
- Every claim in a reply carries its evidence or a label in the same sentence: measured (ran or reproduced it), inferred (walked the path or pointed at the line), or guess.

## Playbooks

Select the narrowest match.

- **Investigation.** Read-only question: how does X work, why was Y built this way, are we sure about Z. `playbooks/investigation.md`.
- **Bug fix.** Reproduce, find the cause, fix with runtime evidence. `playbooks/bug-fix.md`.
- **Perf issue.** A measured slowness to trace and improve against a baseline. `playbooks/perf-issue.md`.
- **Feature.** New or changed behavior, built from a named data shape. `playbooks/feature.md`.
- **Refactoring.** A behavior-preserving change to structure or shape. `playbooks/refactoring.md`.
- **Large change.** A cross-cutting migration or multi-part effort that matches no narrower playbook, or work the user reviews after stepping away. `playbooks/large-change.md`.
- **Prototype.** A throwaway sketch to settle a design or behavioral question by observing it. `playbooks/prototype.md`.
- **Authoring a skill.** Writing or editing a SKILL.md. `playbooks/authoring-a-skill.md`.
- **Eval.** Testing how a skill or prompt change affects agent behavior before promoting it. `playbooks/eval.md`.
- **Merge conflicts.** A branch with unresolved conflicts. `playbooks/merge-conflicts.md`.
- **PR review prep.** Make an existing PR easy to review. `playbooks/pr-review-prep.md`.
- **Babysit.** Drive a PR or stack to merge-ready: conflicts, review threads, CI. `playbooks/babysit.md`.
- **Shipping.** Merge or land when asked: verify the head, merge, run the named post-merge steps. `playbooks/shipping.md`.
- **Autonomous run.** Drive one task to a predicate without stopping ("run until done", "im afk, continue until finished"). `playbooks/autonomous-run.md`.
- **Handoff.** Stop cleanly and write a resume note, on a pause, going offline, or imminent compaction. `playbooks/handoff.md`.
- **Session pickup.** Resume or take over another agent's in-flight work. `playbooks/session-pickup.md`.
- **Opening a PR.** Delivery stage for implementation work. `playbooks/opening-a-pr.md`.
