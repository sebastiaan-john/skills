---
name: swarm
description: Run explicitly requested parallel coverage, experiments, or independent work partitions and return one report.
---

# Swarm

Fan out N parallel workers, wait, aggregate, and return one report.

## Phase A: Frame

1. State the done predicate and the artifact or report the swarm must return.
2. Choose the shape. Partition into slices, race N workers on identical briefs, or mix both. For a race or mixed shape, declare `first pass`, `rank all`, or `best-of` before spawning.
3. Set N from the user or derive it from the shape. N is total workers, not the harness's concurrency limit.
4. Select `swarm workers` through the [delegation guide](../poteto-mode/references/harness.md). Name each engine for a model race.

## Phase B: Fan out

Give each worker its slice, starting revision and separate writable paths or isolated checkout. Run independent workers concurrently, up to the [capacity](../poteto-mode/references/harness.md) of the machine, and queue the rest. Collect results with evidence and report any dropout.

## Phase C: Aggregate

For coverage, every required slice needs a result. For a race, apply the selection rule declared up front.

## Phase D: Report

Return one consolidated in-chat report: a compact result table, one-line evidenced issues, explicit gaps or dropouts, and the race rule when used. Summarize; leave raw worker output out.
