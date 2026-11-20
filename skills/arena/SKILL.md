---
name: arena
description: Compare independent candidate designs or implementations and verify the selected result.
---

# Arena

Fan out N parallel attempts at the same task. Read every candidate end to end. Pick the strongest as the base. Graft the best ideas from the others into it. Verify the synthesized result.

## Start

Open a todolist with one entry per phase before launching anything, so no phase silently disappears during the autonomous run.

1. Frame
2. Fan out
3. Cross-judge
4. Pick
5. Graft
6. Verify

## Phase A: Frame

The N candidates receive the same prompt, so the prompt is the contract. Get it right before spawning anything.

1. State the artifact each candidate is producing.
2. Derive the rubric: 3-6 concrete gradeable criteria for *this* task. Concrete: `Adds a --dry-run flag that skips writes`. Vague: `code is correct`. The rubric is the picker's tool in Phase D; candidates only see the task.
3. Pick the runners. Use `arena runners` from `~/.agents/pstack-models.md` when present, otherwise the Model routing section of the delegation guide (`~/.agents/skills/poteto-mode/references/harness.md`), and spawn per that guide. Honor a requested candidate count and use distinct models when available. Spawn more when the arena covers multiple design directions. Use the same engine N times when the work is generation-bound rather than judgment-sensitive.
4. Give each candidate its own output location (a git worktree where possible, otherwise `/tmp/arena-<slug>/candidate-<n>/`).

## Phase B: Fan out

Spawn all N delegates in one message, in the background, each with the task, the path to the shared grounding, its own output path, and instructions to produce both the artifact and a short rationale.

The rationale is mandatory: it names the alternatives the candidate considered and what it rejected, which tells you whether its structure is principled or accidental and makes Phase E grafting reliable.

If a candidate fails to produce output, proceed with N-1 and note the dropout.

## Phase C: Cross-judge

After every Phase B candidate completes, spawn one read-only judge delegate on an engine from `arena cross-judge pool` in `~/.agents/pstack-models.md` when present, otherwise an independent judge chosen through the delegation guide. The judge never runs on the lead's provider: take the first pool entry on another provider, and when none can run, skip the judge and say so. The judge sees the rubric and the candidates by path label, scores each criterion, and recommends a base with rationale. It runs while you read in Phase D. A judge spawned while candidates are still writing sees partial or empty outputs and reports them as dropouts.

## Phase D: Pick a base

Read every candidate end to end before picking; skimming favors whichever surface looks most familiar.

Score each candidate against the rubric criterion by criterion, not on holistic feel. Compare against the cross-judge when Phase C ran one. Agreement does not confirm correctness. Disagreement can reflect a legitimate tradeoff, missing evidence, or a weak rubric. Check the consequential claims before deciding.

Pick the candidate a future maintainer can extend most easily without breaking invariants. When two feel tied, prefer the cleaner boundary or smaller surface area.

## Phase E: Graft

Walk each losing candidate once more for what is worth porting into the base, usually one or two things per candidate.

Fold each graft in by hand, redesigning as if it had been part of the design from the start, so the result stays coherent under one mental model.

Record what was grafted from which candidate, and what was rejected and why. The rejection notes are the highest-signal part of the record.

Convergence is worth noting, but the shared shape still needs verification. No graft is required when the alternatives add nothing useful. Divergence may expose real tradeoffs; rerun only when a missing requirement or failed comparison warrants it.

## Phase F: Verify

Drive the synthesized artifact on the real surface, with the same scrutiny as any other output.

If verification surfaces a problem the arena did not catch, either Phase A was wrong (re-frame and re-run) or one candidate caught it and you missed the graft (go back to Phase E).

## Outputs

One synthesized artifact. One short synthesis note alongside it, naming the base and why, the cross-judge's verdict or that Phase C skipped the judge, the grafts (with source candidate), the rejections, any dropouts, and the verification result.
