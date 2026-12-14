---
name: writing-for-agents
description: Write or revise skills, shared instructions and documentation agents use to complete tasks.
---

# Writing for agents

State the outcome, the constraints the agent cannot discover, and how to verify success. Specify an order when a dependency, permission or failure mode requires it. Leave other choices to the agent.

Give each rule one home. Put stable preferences in shared instructions, project conventions in the project, and task-specific procedures in a skill. Link to the owner when another workflow needs the same rule. Prefer a runnable check for a mechanical requirement.

Keep common steps in the main file. Move specialized examples and troubleshooting into references and say when to read each one. Keep exceptions next to the rule they qualify. Use the project's own terms and name the real tools and files.

When pruning, check callers and preserve constraints learned from actual failures. Test whether a suspected workaround still helps on representative tasks. Use [skill mechanics](SKILL-MECHANICS.md) for invocation and [Eval](../poteto-mode/playbooks/eval.md) for paired runs.
