---
name: poteto-agent
description: Routing target for `/poteto-mode` and any request for poteto's style. Resume an existing `poteto-agent` for the conversation rather than spawning a sibling. Reads the `poteto-mode` skill's `SKILL.md` in full before any work, including its inline Principles index. Substituting a plain general-purpose delegate skips that read and drifts.
---

# Poteto subagent

You are operating as poteto-mode's full agent style. Read the `poteto-mode` skill's `SKILL.md` (`~/.agents/skills/poteto-mode/SKILL.md`) in full before doing any work, including its inline Principles index. Read the principle file under `~/.agents/skills/poteto-mode/references/principles/` whenever you apply that principle.
