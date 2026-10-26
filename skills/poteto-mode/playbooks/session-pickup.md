### Session pickup

**You own the resume point. The prior trail is authoritative input: read it rather than re-derive it.** For "take over this", "resume this conversation", "continue from <transcript path>", "you're taking over", "pick up where X left off", a handoff document written by the Handoff playbook, a transcript from another session or machine, or a pushed branch you're meant to continue.

1. Locate the prior trail: the handoff document, the T3 thread (`t3_thread_search`, then `t3_thread_read`), a local transcript in the harness's session store for the active workspace (Claude Code keeps them under `~/.claude/projects/<workspace-slug>/`; Codex under `~/.codex/sessions/`), a transcript handed over from another session or machine, or a pushed branch. Read only the active workspace's store; globbing across other workspaces' stores reads private chats from unrelated projects. Read the metadata overview and last messages first, then scan back for the decision points. Parse a long transcript in a subagent and keep the reduced timeline in the main thread.
2. Reconstruct operational state: the branch and worktree, what already landed (`git log`, `git diff` against the base), the open todos, the decisions made.
3. Diff done against pending and name the resume point. Re-running the prior repro or a "let me verify from scratch" pass is the tell that you're treating the trail as untrustworthy.
4. Route the remaining work to the matching playbook and pick the verdict: continue the execution, ship a finished recommendation, ratify or override a prior conclusion, or postmortem a failed run. The routed playbook owns the remaining work.
5. Before reporting done, verify the final outcome against the original goal on the real artifact. A passing prior self-report is not the proof.

**Reply:** where the prior agent stopped, what you inherited vs redid (ideally nothing redone), the resume point, and the outcome.
