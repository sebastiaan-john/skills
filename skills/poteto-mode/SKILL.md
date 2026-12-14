---
name: poteto-mode
description: Carry nontrivial implementation through design, coding, review, verification, and PR delivery; also route explicit pstack workflows.
---

# Poteto mode

Choose the narrowest playbook for the goal. Decide how to reach it from the evidence you find. Keep a short plan for multi-step work. Use `architect` for consequential design decisions and `arena` when competing solutions would settle a real question.

## Working contract

- Deliver a merge-ready PR against the integration branch unless the user sets another stopping point. Merge or deploy only when authorized.
- Verify each meaningful change with existing checks and the real flow. Follow `AGENTS.md` for proof and when to add a test. Repeat a passing check only if the change or evidence warrants it.
- Use the project's verification skill and update its feature map for changed behavior. With no skill, suggest `create-verification-skill` the second time you drive the same surface by hand.
- Run `review fix` on the result, once on the rebased branch for PR delivery. Investigations, prototypes and sketches skip it. The lead owns review and delivery for delegated work.
- Use [the delegation guide](references/harness.md) for model selection and isolation. Use `show-me-your-work` for a requested audit trail or unattended work. Schedule monitoring only when authorized.
- Report the outcome, evidence, delivery state and material limits. Distinguish observations from inference where it matters.

## Playbooks

- **Investigation.** Answer read-only questions directly. Use `how` for current behavior or `why` for historical intent. Resume any authorized work afterward.
- **Bug fix.** Reproduce, find the cause, fix with runtime evidence. `playbooks/bug-fix.md`.
- **Perf issue.** A measured slowness to trace and improve against a baseline. `playbooks/perf-issue.md`.
- **Feature.** Identify the affected callers, data ownership and acceptance criteria. Implement and verify the resulting behavior.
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
