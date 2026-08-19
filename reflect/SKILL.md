---
name: reflect
description: Spawn three parallel review subagents over the active transcript, surface learnings, and route each to a concrete edit on an existing skill. Use when the user says reflect.
---

# Reflect

Mine the current conversation for durable learnings, then route them into skill edits.

## When to invoke

- The user said "reflect" or "/reflect".
- A complex task (5+ tool calls) just landed cleanly and the recipe is worth keeping.
- The agent hit dead ends, found the working path, and the path generalizes.
- The user corrected the agent's approach mid-task.
- A non-trivial workflow emerged that isn't captured anywhere.

Skip when the conversation is trivial, off-topic, or already covered by an existing skill the parent followed correctly. One-offs are not learnings.

## Process

### 1. Locate the active transcript

The parent finds its own transcript file before fanning out.

- Claude Code: transcripts live in `~/.claude/projects/<slug>/` as `.jsonl` files, where `<slug>` is the working directory path with slashes replaced by dashes. Use only the current workspace's slug directory. Do not glob across `~/.claude/projects/*/`. That crosses workspace boundaries and reads private chats from unrelated projects.
- Codex: session rollouts live under `~/.codex/sessions/` in date-sharded directories. Take only candidates whose entries reference the current working directory.

```bash
ls -t ~/.claude/projects/<slug>/*.jsonl 2>/dev/null | head -10        # Claude Code
ls -t ~/.codex/sessions/*/*/*/rollout-*.jsonl 2>/dev/null | head -10  # Codex
```

For each candidate, read the first few JSONL lines and check they contain the conversation's opening user prompt. Take the matching path. If no path resolves, write a tight digest of the session and pass that instead.

### 2. Spawn three reviewers in parallel

Three delegates in one batch so they run in parallel, spawned per the delegation guide (`~/.agents/skills/poteto-mode/references/harness.md`), with each lens's engine resolved from `~/.agents/pstack-models.md` (defaults below). Do not spawn them read-only: reviewers need MCP access for context lookups (tickets, chat threads, observability traces referenced in the transcript), and read-only delegates can lose MCPs. The prompt forbids file writes; the parent applies edits.

| Lens | Role | Prompt template |
|---|---|---|
| Judgment | `reflect judgment` (default `claude:fable`) | `references/judgment-reviewer.md` |
| Tooling | `reflect tooling` (default `codex:gpt-5.6-sol`) | `references/tooling-reviewer.md` |
| Divergent | `reflect divergent` (default `claude:fable`) | `references/divergent-reviewer.md` |

If an engine's CLI is unavailable (command not found, not authenticated), fall back to `inherit` for that entry, note the substitution in the reply, and do not block the review. A role set to `inherit` (alias `auto`) runs on the parent harness model with no override.

Pass each template verbatim, substituting the transcript path or digest where marked. Reviewers return findings in their reply.

### 3. Synthesize

One delegate, spawned per the delegation guide on the `reflect synthesizer` role (default `claude:fable`), not read-only. The synthesizer's quality check includes spot-verifying citations, which can require MCP access; read-only delegates can lose MCPs. Use `references/synthesizer.md` verbatim, with each reviewer's full output inlined where marked. The synthesizer returns a structured Accepted / Rejected / Backlog list.

### 4. Structural enforcement check

Sanity-check the synthesizer's Accepted list. For any item that would be enforced more reliably by a lint rule, script, metadata flag, or runtime check, move it from Accepted to Backlog. The synthesizer already applies this criterion; this is a final pass before edits land. See the **encode-lessons-in-structure** principle (`~/.agents/skills/poteto-mode/references/principles/encode-lessons-in-structure.md`).

### 5. Apply

Before applying any Accepted edit, present the synthesizer's full Accepted/Rejected/Backlog output to the user and wait for explicit approval. The user picks which subset to apply and may redirect routings. Skill changes affect every future agent in the org; do not auto-apply.

Backlog items file to whatever devex / backlog tracker your team uses automatically. Those are tracker submissions, not skill edits. Only the Accepted list waits for approval.

For each approved Accepted item, follow the Routing field exactly:

- Trivial existing-skill edit (a one-line bullet, a tightened sentence, a stale fact corrected): parent does directly.
- Substantive existing-skill edit (a new section, a new pattern table, more than ~10 lines): follow the authoring-a-skill playbook (`~/.agents/skills/poteto-mode/playbooks/authoring-a-skill.md`) and run its draft / test / iterate loop.
- `tune description: <skill path>` (the skill exists but didn't trigger when it should have): run the authoring-a-skill playbook's description-optimization loop.
- `new skill: <kebab-name>`: hand creation to the authoring-a-skill playbook. Do not invent the shape ad hoc.

If your environment ships a SKILL.md validator, run it on every touched skill before declaring done. Skip this step if it doesn't.

### 6. Summarize for the user

Short list, no preamble:

- Edits applied: `<skill path>`. What changed, one line each.
- New skills created: `<skill path>`. One line each (rare).
- Backlog filed to the devex tracker: `<issue title>` (`<tags>`). One line each.
- Dropped: one line per rejected finding + reason from the synthesizer.
