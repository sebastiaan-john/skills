# Skill mechanics

Use a `skills/<name>/SKILL.md` with YAML frontmatter. Match `name` to the directory. Start `description` with the task and include the condition that distinguishes it from nearby skills.

Allow implicit invocation when an agent should recognize the task on its own. Check a realistic request and a nearby request that should leave the skill idle.

For a shortcut the user invokes explicitly, set both policies and keep a short human-facing description.

- In `SKILL.md` frontmatter for Claude and Antigravity, set `disable-model-invocation: true`.
- In `agents/openai.yaml` for Codex, set `policy.allow_implicit_invocation` to `false` under the `policy` mapping.

Share a reference file when several skills need the same material. A manual command can point to that file without requiring other agents to invoke the command.
