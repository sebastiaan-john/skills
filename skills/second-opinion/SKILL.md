---
name: second-opinion
description: Use when another coding agent's perspective could help you reason more carefully, notice blind spots, or choose a better next step.
---

# Second Opinion

Ask the other model for a focused, workspace-aware perspective without letting it edit files. Use this to compare reasoning, catch blind spots, validate a plan, review code, or get an alternative approach.

## Model Selection

- Claude asks Codex; Codex asks Claude.
- Honor an explicit user choice of model.

## Default Prompt

Use the same prompt body for either target model.

```text
Give a thoughtful second opinion. Think deeply, apply common-sense reasoning, and call out blind spots or weak assumptions.

Question:
{question_or_decision_under_review}

Context:
{relevant_files_snippets_constraints_failed_attempts_or_command_output}

Respond concisely with assumptions, risks or disagreement points, and your recommendation.
Do not modify files or run write operations.
```

## Ask Codex From Claude

Use `codex exec` in read-only, ephemeral mode, rooted at the current workspace. Pass the default prompt on stdin:

```bash
cat <<'PROMPT' | codex exec --ephemeral -s read-only -C "$PWD" -
{DEFAULT_PROMPT}
PROMPT
```

Codex command facts:

- `codex exec` is the non-interactive Codex command.
- `-s read-only` selects the read-only sandbox.
- `-C "$PWD"` sets the workspace root.
- `-` makes Codex read the full prompt from stdin.
- `--ephemeral` avoids persisting session rollout files to disk.
- If stdin is piped and a prompt argument is also provided, Codex treats stdin as extra context; prefer `-` when assembling the whole prompt yourself.

## Ask Claude From Codex

Use `claude -p` in non-interactive print mode, with tools restricted to read-only workspace inspection. Pass the default prompt on stdin and use the positional prompt as the instruction:

```bash
cat <<'PROMPT' | claude -p --tools "Read,Grep,Glob,LS" --no-session-persistence "Answer the second-opinion prompt from stdin. Do not modify files."
{DEFAULT_PROMPT}
PROMPT
```

Claude command facts:

- `claude -p` or `claude --print` prints a response and exits instead of opening interactive mode.
- A prompt can be supplied as a positional argument; piped stdin is processed as additional content for that prompt.
- `--tools "Read,Grep,Glob,LS"` restricts Claude to read-only built-in tools for workspace inspection.
- `--no-session-persistence` avoids saving a resumable Claude session for this one-off opinion.
- Use plain text output by default. Add machine-readable output flags only when the caller explicitly needs automation.

## Use The Opinion

Use the other model's answer as a reasoning aid, not a verdict. Look for blind spots, better framings, missing risks, and alternative approaches. Integrate the useful parts into your next step. Surface the second opinion to the user only when they asked to see it, when it changes your recommendation, or when a meaningful disagreement remains.

## Failure Handling

- If the target CLI is not installed, report the missing command and suggest installing or authenticating it.
- If the target CLI errors because of permissions, auth, workspace trust, or tool restrictions, show the important error text and ask whether the user wants to troubleshoot.
- Do not retry with broader permissions unless the user explicitly asks for that escalation.
