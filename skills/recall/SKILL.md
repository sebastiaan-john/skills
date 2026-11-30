---
name: recall
description: Recover relevant prior working context when the user asks to recall or resume work.
---

# Recall

**Before you start or resume work, rebuild the user's recent working context and hand back a tight capsule of where things stand and what to do next.** Use for "recall my work on X", "catch me up", "what have I been working on", or "where did I leave off".

Read only what the in-scope threads need, then stop. The heavy reading fans out to parallel subagents; the main thread keeps only their findings and the final brief.

Context lives in two records. Your own chat history holds what you did and decided. The shared record holds what happened around the same code under other names: the symptoms users keep reporting, the fixes that shipped and got reverted, the errors still firing in prod. That second record lives in source control, the issue tracker, chat, long-form docs, and error tracking. A feature with a long bug tail keeps most of its story there, beyond what your transcripts show.

Start with T3's own threads: `t3_thread_search` finds them by title, branch, PR, and message text, and `t3_thread_read` reads one. Its index is not exhaustive, so then search the raw transcripts per provider when they exist. Claude Code transcripts live at `~/.claude/projects/<slug>/<uuid>.jsonl`, where `<slug>` is the workspace path with each "/" turned into "-" (so `/Users/you/proj` becomes `-Users-you-proj`). Codex sessions live at `~/.codex/sessions/<year>/<month>/<day>/rollout-*.jsonl`, partitioned by date rather than workspace, so match them to the workspace by the cwd recorded in the session's opening lines. Antigravity sessions live at `~/.t3/userdata/providers/antigravity/*/antigravity-acp/brain/<conversation-id>/.system_generated/logs/transcript.jsonl`, which is not split by workspace; match them by the workspace path (literal or URL-encoded) in the opening lines before reading further. Every line is one chat message.

1. Classify, then route. One specific prior chat to resume is the `session-pickup` playbook (`~/.agents/skills/poteto-mode/playbooks/session-pickup.md`), not this. A human-readable summary of your work is a different task. If the user already gave you a full state capsule (paths, branch, the change), use it and skip the mining.
2. Lock the scope before searching. Pin the window ("recent" is a real range, default the last 7 days), the topic if named, and the workspace (default the active one; read another project's transcripts only when asked). State the scope back. Keep "all" meaning all, never a quiet "recent N".
3. Fan out across your chat history. Spawn parallel delegates per `~/.agents/skills/poteto-mode/references/harness.md` at reduced effort, each taking a slice of the corpus. Tell every delegate to order candidates by real modification time (`ls -t`), never by UUID name; to grep the topic first and read only the matching chats and their relevant regions; and to skip the current chat plus obvious noise (subagent, eval, and test chats). Each returns one block per chat: topic, the user's goal, decisions, open threads, struggles and corrections, and artifacts (PRs, tickets, branches), each citing the chat UUID. For one or two chats, search directly instead.
4. Sweep the shared record whenever the topic names a feature, file, subsystem, area, or bug, including "my work on X". This is the default, not a judgment call: a named target carries history your own transcripts never show. Delegate one investigator per source per `~/.agents/skills/poteto-mode/references/harness.md`, each with the read tools its source needs, and ask each "what's the current state, what's been tried and didn't hold, and what are users still reporting". Run them in parallel with the chat-history mining. Null results are findings; skip an unavailable MCP and say so. Skip this step only for pure activity recall with no named target ("what did I do this week").
5. Verify against live state. A transcript or a stale ticket is history, not current truth, so check the surfaced branches with `git`, the PRs with T3's PR tools, and the tickets in their tracker. When the answer hinges on what an agent actually did (the tools it ran, files it read, errors it hit), read the full transcript, not just a trimmed local copy.
6. Write the brief to the contract below. Group by thread. Stay on the named topic.

## Output contract

Lead with the capsule, then the thread status, then the problems, then the next move. Deeper detail goes below or gets cut.

- **Capsule.** At most 5 bullets. What this work is and where it stands overall.
- **Threads.** One line each, prefixed with exactly one status tag: `[merged #N]`, `[open PR #N]`, `[in flight <branch>]`, `[verified, uncommitted]`, `[reverted #N]`, or `[planned, not started]`. Every thread gets a tag.
- **Problems.** At most 5, the recurring ones. Include the symptoms users keep reporting and any fix that shipped and was reverted, so the next attempt starts where the last one failed.
- **Next move.** The single most useful next action, concrete.

An adjacent feature or ticket stays out unless it blocks this one. When the capsule and thread lines outgrow a screen, cut detail before you cut threads. Cite chat findings by UUID and shared-record findings by their source (PR #, ticket ID, chat permalink, error-tracker issue), and sanitize private context before any public output.
