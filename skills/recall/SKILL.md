---
name: recall
description: Recover recent work or decisions across conversations. Use session pickup for one specific handoff.
---

# Recall

Use a supplied summary when it answers the question. To resume one specific conversation, follow [Session pickup](../poteto-mode/playbooks/session-pickup.md).

Stay within the requested topic, period and workspace. Default to the active project and the last seven days for "recent". Honor an explicit request for all matching work. Exclude the current conversation and unrelated agent runs.

Start with `t3_thread_search` and read relevant results with `t3_thread_read`. If the index misses relevant work, check the matching provider's transcripts. Confirm the workspace in the opening metadata before reading content. Sort by modification time, not UUID.

- Claude Code stores `<uuid>.jsonl` under `~/.claude/projects/<workspace-slug>/`.
- Codex stores `rollout-*.jsonl` under `~/.codex/sessions/<year>/<month>/<day>/`.
- Antigravity stores `transcript.jsonl` under `~/.t3/userdata/providers/antigravity/*/antigravity-acp/brain/<conversation-id>/.system_generated/logs/`. Match the literal or URL-encoded workspace path.

Check live branch, PR or issue state before reporting it as current. Consult shared records such as chat, documentation or error reports only for an unresolved question that affects the answer. Delegate independent searches if the volume warrants it.

Summarize what happened, what remains open and the next useful action. Link to the supporting threads and records. Distinguish past decisions from current facts and name any material gaps.
