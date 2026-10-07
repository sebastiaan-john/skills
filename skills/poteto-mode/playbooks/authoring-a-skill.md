### Authoring or modifying a skill

Load `writing-for-agents` first. It owns the writing rules (context pointers, the two loads, information hierarchy, completion criteria, leading words, pruning), and its `SKILL-MECHANICS.md` owns frontmatter and the invocation choice. This playbook adds only what is specific to this stack. Preserve the user's working preferences; do not turn a model-specific observation into a universal rule without evidence.

1. Define the task, trigger, outcome, and boundaries. Reuse an existing skill when it already owns the procedure. Put stable preferences in the shared instruction file, specific procedures in a skill, and long examples in references.
2. Make optional dependencies explicit with a useful fallback. Skills must respect the current request, permissions, available tools, and prior authorization. Do not make them recursively load themselves through wrappers.
3. Validate frontmatter and relative references. For a manual skill, Claude's `disable-model-invocation` and Codex's `agents/openai.yaml` policy are separate mechanisms; set both. Preserve intended scheduling behavior when changing invocation policy.
4. Check representative trigger and non-trigger examples, and one realistic execution path when feasible. For executable helpers, run focused behavior tests. For prompt changes, compare real task outcomes when available; a static check establishes consistency but cannot prove model quality.
5. Deliver according to the task's stopping point. Use **Opening a PR** for an authorized pstack delivery, or return the local diff when requested. Do not install the edited skill globally unless installation is in scope.

**Reply:** the changed behavior, why it helps, verification performed, and anything still requiring a real task trial.
