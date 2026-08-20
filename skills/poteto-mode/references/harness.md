# Delegation guide

How pstack skills spawn delegates, pick models, and run work in the background on each harness. Every ported skill that says "per the delegation guide" means this file. The two supported harnesses are Claude Code and OpenAI Codex CLI. Detect which one you are: Claude Code has the `Agent` tool; Codex does not.

## Roles and engines

Skills name a **role** (`interrogate reviewers`, `feature, refactoring`, `judgment and prose`, ...). Roles resolve to **engines** via `~/.agents/pstack-models.md` when that file has a line for the role, else via the defaults printed in the skill. An engine is one of:

- `claude:<model>` — a Claude model. `<model>` is `fable`, `opus`, `sonnet`, or `haiku`.
- `codex:<model>` — an OpenAI model run through the Codex CLI, e.g. `codex:gpt-5.6-sol`.
- `inherit` (alias `auto`) — the parent harness's own model, no override.

Panel roles hold a comma-separated list; one delegate runs per entry, and the list length sets the fan-out. `inherit` entries still count toward the fan-out.

If an engine's CLI is unavailable (command not found, not logged in), fall back to `inherit` for that entry, say so in the reply, and keep going. Never block the task on a missing engine.

## Spawning a delegate

### From Claude Code

- Engine `inherit` or `claude:*` — use the `Agent` tool. Pass `model` for `claude:*` (`fable`, `opus`, `sonnet`, `haiku`); omit it for `inherit`. Read-only delegates use `subagent_type: "Explore"`; anything that writes uses the default general-purpose type. Independent delegates go out in one message so they run in parallel.
- Engine `codex:*` — use Bash. Prompt on stdin, workspace rooted at the repo:

  ```bash
  cat <<'PROMPT' | codex exec --ephemeral -m <model> -s read-only -C "$PWD" -
  <the delegate prompt>
  PROMPT
  ```

  `-s read-only` for reviewers and investigators; `-s workspace-write` for code-writing delegates. Add `--enable` features only if the skill asks. Run long codex delegates with `run_in_background: true` on the Bash call.

### From Codex

- Engine `inherit` or `codex:*` — use your native subagent/collab mechanism if this build has one. Otherwise run a child Codex:

  ```bash
  cat <<'PROMPT' | codex exec --ephemeral -m <model> -s workspace-write -C "$PWD" -
  <the delegate prompt>
  PROMPT
  ```

  (`-s read-only` for reviewers; omit `-m` for `inherit`.) Background it with the shell (`... > /tmp/<label>.log 2>&1 &`) and poll the log.
- Engine `claude:*` — use the Claude Code CLI in print mode. Read-only:

  ```bash
  cat <<'PROMPT' | claude -p --model <model> --tools "Read,Grep,Glob,LS" --no-session-persistence "Answer the prompt from stdin. Do not modify files."
  <the delegate prompt>
  PROMPT
  ```

  For a code-writing Claude delegate use `--permission-mode acceptEdits` and drop the `--tools` restriction.

## Delegate hygiene (both harnesses)

- Pass file pointers, not inlined file contents, unless the delegate cannot read the workspace.
- One consolidated prompt per delegate. Do not chain interrupts; fire a fresh delegate with consolidated scope instead.
- You own every delegate's work: review the diff, write your own summary.

## Background work

- Claude Code: subagents already run without blocking; long shell commands take `run_in_background: true`. Long-running loops use `/loop` or a scheduled wakeup if available.
- Codex: background shell jobs with output redirected to a log file; automations for scheduled or recurring runs.

## Agents

pstack ships two agent definitions in `~/.agents/agents/`: **poteto-agent** (the full mode as a delegate) and **Comment Sicko** (read-only comment reviewer).

- Claude Code: they are installed into `~/.claude/agents/`, so pass `subagent_type: "poteto-agent"` (or `"Comment Sicko"`) to the `Agent` tool directly.
- Codex, or any CLI-bridged delegate: emulate by prefixing the delegate prompt with:

  > Read `~/.agents/skills/poteto-mode/SKILL.md` in full, including its Principles index, before doing any work. Then:

  (For Comment Sicko, prefix with the contents of `~/.agents/agents/comment-sicko.md` instead, and keep the delegate read-only.)

Use a poteto-agent delegate for any code-writing delegate spawned inside a playbook step. Routed workflow skills (`how`, `why`, `interrogate`, `reflect`, `swarm`) prescribe their own delegate setup; respect what the skill prescribes.

## Asking the user

Where a skill says "ask the user": Claude Code uses the AskUserQuestion tool; Codex asks in its reply. Both harnesses keep pstack's rule: prefer settling empirical forks with a prototype over asking.
