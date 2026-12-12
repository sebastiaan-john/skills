### Eval

Compare a proposed skill or prompt with the current version. Keep the comparison hidden from the agents doing the work.

**Blinding**

- No `eval`, `test`, `judge`, `experiment`, `rubric`, `score`, `compare`, `benchmark`, `candidate`, or `arena` in any directory, file, or prompt the candidate sees.
- The candidate prompt looks like an organic user request that states the goal, not the meta: "build me a small todo cli", not "show me how you follow the skill".
- Ask for design notes generally, never for a list of which skills or files the candidate applied; that meta-prompt inflates citation behavior.
- Name directories and slugs as a user might (project-shaped), not `candidate-1` or `agent-a`.
- Candidates never learn other candidates exist.
- The judge can know it's judging but sees outputs by sanitized label only, never by model name.

**Steps**

1. Decide which observable results would justify the change. Write checks for them before the run. Reserve a short rubric for judgments the checks cannot settle.
2. Choose realistic user requests. For a trigger change, include a request that should leave the skill idle.
3. For each task and model, run both versions in separate fresh environments. Keep the prompt, starting files, tools and reasoning effort identical. Use the delegation guide for isolation. When comparing models, hold the skill fixed.
4. Check the outputs and the active workspace's transcripts (see **Session pickup**, step 1). Confirm which files each agent read and whether it saw the other version. Report missing runs and contamination.
5. Run the checks first. If judgment still matters, use **Arena**, Phase C, to ask one blind judge to grade both sets together against the same rubric. If no independent judge is available, disclose that you graded alone.
6. Read the outputs yourself. Investigate disagreements and repeat close comparisons when another run could change the decision.

**Reply:** Show the paired results and any limits. Recommend keeping, revising or dropping the change.
