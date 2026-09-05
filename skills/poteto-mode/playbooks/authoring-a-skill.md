### Authoring or modifying a skill

Write instructions that change a useful decision or encode a reusable procedure. Preserve the user's working preferences; do not turn a model-specific observation into a universal rule without evidence.

1. Define the task, trigger, outcome, and boundaries. Reuse an existing skill when it already owns the procedure. Put stable preferences in the shared instruction file, specific procedures in a skill, and long examples in references.
2. Write a short, front-loaded description of when the skill applies. Keep its body focused. Explain a rule briefly when the reason helps apply it correctly. Avoid rigid itineraries, required agent counts, repeated instructions, or global triggers for ordinary syntax and prose.
3. Make optional dependencies explicit with a useful fallback. Skills must respect the current request, permissions, available tools, and prior authorization. Do not make them recursively load themselves through wrappers.
4. Validate frontmatter and relative references. Use the harness-supported invocation controls when a skill should be manual: Claude's `disable-model-invocation` and Codex's `agents/openai.yaml` policy are separate mechanisms. Preserve intended scheduling behavior when changing invocation policy.
5. Check representative trigger and non-trigger examples, and one realistic execution path when feasible. For executable helpers, run focused behavior tests. For prompt changes, compare real task outcomes when available; a static check can establish consistency but cannot prove model quality. Subjective preferences can still be assessed against concrete user examples.
6. Deliver according to the task's stopping point. Use **Opening a PR** for an authorized pstack delivery, or return the local diff when requested. Do not install the edited skill globally unless installation is in scope.

**Reply:** the changed behavior, why it helps, verification performed, and anything still requiring a real task trial.
