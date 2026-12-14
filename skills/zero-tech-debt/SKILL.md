---
name: zero-tech-debt
description: Rework a change around its intended end state and remove unnecessary compatibility code.
disable-model-invocation: true
---

Apply the [end-state lane](../review/references/lanes/end-state.md) as edits in the current agent. Check consumers before removing compatibility code. Verify the affected flows, including navigation, permissions and persisted state where relevant.
