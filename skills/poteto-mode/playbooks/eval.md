### Eval

**You own the experiment design. Plan, blind, run, synthesize.**

Evals test how a change affects agent behavior before promoting it: a new skill variant, a structural change, a prompt tweak. The failure mode is the observer effect: an agent that knows it's being evaluated behaves differently, so candidates run blind.

**Non-negotiables for blinding:**

- No `eval`, `test`, `judge`, `experiment`, `rubric`, `score`, `compare`, `benchmark`, `candidate`, or `arena` in any directory, file, or prompt the candidate sees.
- The candidate prompt looks like an organic user request that states the goal, not the meta: "build me a small todo cli", not "show me how you follow the skill".
- Ask for design notes generally, never for a list of which skills or files the candidate applied; that meta-prompt inflates citation behavior.
- Name directories and slugs as a user might (project-shaped), not `candidate-1` or `agent-a`.
- Candidates never learn other candidates exist.
- The judge can know it's judging but sees outputs by sanitized label only, never by model name.
- Comparing two variants: one judge scores both sets in a single pass on one scale, blind to which set each came from. Two judge runs with different prompts don't compare; the calibration drifts.

**Steps:**

1. **Frame.** State what variant is under test and what behavior counts as success. Write the rubric (3-6 concrete criteria) for the judge only.
2. **Set up sanitized environments.** Per-candidate working dir with the variant in place. Plant any context an organic task would have: a project skeleton, the skills the candidate would naturally read.
3. **Author one organic prompt.** What a user would type, with no leakage of what's being measured.
4. **Spawn N parallel candidates** on different engines per the **arena** skill's Phase B. Each works in its own sanitized dir; same prompt to each.
5. **Spawn one blinded judge** on a different model family per the **arena** skill's Phase C. When Phase C skips the judge, say so and grade alone; a promotion then rests on your reading only.
6. **Grade from transcripts, not self-report.** Read each candidate's transcript from the active workspace's session store (locations and the cross-workspace limit in **Session pickup** step 1) and note which files it actually opened. Citing a skill is not reading its file, and reading it is not applying it. Grade from the files it really read plus the shape of the code.
7. **Read every candidate output yourself** end to end and compare to the judge's verdict when there is one. Disagreement means a model is biased or the rubric is ambiguous. Synthesize.

**Reply:** variant under test, rubric, per-candidate notes, the judge's verdict or that no judge ran, your synthesis, and a recommendation for whether to promote the variant.
