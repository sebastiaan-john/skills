# skills

Personal [Agent Skills](https://vercel.com/docs/agent-resources/skills), subagent definitions, and global instructions for Claude Code and Codex, kept in one repo and installed into your home directory with a single script.

```
skills/<name>/SKILL.md   one folder per skill
agents/<name>.md         Claude Code subagent definitions
AGENTS.md                global instructions (single source of truth)
CLAUDE.md                "@AGENTS.md" — Claude Code's view of the same file
install.sh               publishes all of the above into ~/.agents, ~/.claude, ~/.codex
```

## How it works

The install follows the two-tier pattern Vercel uses for agent resources:

```
this repo/skills/<name>/SKILL.md
        │  copy
        ▼
~/.agents/skills/<name>          ← the real files (source of truth on disk)
        ▲  symlink                       ▲  symlink
        │  ../../.agents/skills/<name>   │  ../../.agents/skills/<name>
~/.claude/skills/<name>                 ~/.codex/skills/<name>
(what Claude Code reads)                (what Codex reads)
```

Agent definitions in `./agents/*.md` install the same way to `~/.agents/agents/`,
symlinked from `~/.claude/agents/` (Claude Code subagents; Codex delegates read
them by file path instead).

Global instructions follow the same pattern:

```
./AGENTS.md  ──copy──▶  ~/.agents/AGENTS.md  ◀──symlink──  ~/.codex/AGENTS.md   (Codex)
./CLAUDE.md  ──copy──▶  ~/.agents/CLAUDE.md  ◀──symlink──  ~/.claude/CLAUDE.md  (Claude Code)
```

`CLAUDE.md` starts with `@AGENTS.md` and then carries only Claude Code-specific
sections (subagent model routing, tool-specific notes); everything harness-neutral
lives in `AGENTS.md`. Claude Code resolves the import against the symlink's real
path (`~/.agents/AGENTS.md`), which is why both files are copied next to each other. If a regular file already exists
at a link location (e.g. a hand-written `~/.codex/AGENTS.md`) the installer moves
it to `<file>.bak` rather than overwriting it.

- **`~/.agents/skills/`** holds the real skill folders. Keeping them here (rather than
  directly in `~/.claude`) means any agent — Claude Code, Cursor, Codex — can point at
  the same single source.
- **`~/.claude/skills/`** contains *relative* symlinks (`../../.agents/skills/<name>`)
  into that source. Claude Code discovers skills from this directory. The link is
  relative so it keeps working if your home directory moves.

Each skill is just a folder with a `SKILL.md` (plus any extra files it needs, e.g.
`agents/`). The script auto-discovers every folder containing a `SKILL.md`, so adding a
new skill is nothing more than creating a new folder under `skills/` and re-running the
install.

## Usage

```bash
./install.sh            # install / sync skills, agents and global instructions
./install.sh --prune    # also remove home skills this repo no longer provides
./install.sh --help
```

- **Idempotent.** Re-running mirrors the latest content (`rsync --delete` drops files
  you removed from a skill) and recreates the symlinks, repairing any broken ones.
- **`--prune`** deletes skills from `~/.agents/skills` and `~/.claude/skills` that are no
  longer in this repo — handy after you rename or delete one. It is safe: skills tracked
  in `~/.agents/.skill-lock.json` (installed by another source, such as
  [`mattpocock/skills`](https://github.com/mattpocock/skills)) are never touched, so only
  orphans left by a previous run of *this* script are removed.

## Adding a skill

1. Create `./skills/<name>/SKILL.md` with front matter:
   ```markdown
   ---
   name: <name>
   description: One line telling Claude when to use this skill.
   ---

   # <Name>
   …instructions…
   ```
2. Add any supporting files alongside it.
3. Run `./install.sh`.

## Editing the global instructions

Harness-neutral rules go in `AGENTS.md`; rules that only make sense in Claude Code
(Agent tool params, Workflow opts) go below the `@AGENTS.md` line in `CLAUDE.md`. Run
`./install.sh` afterwards; both harnesses pick up the new content on their next session.

## pstack (universal port)

A harness-neutral port of [pstack](https://github.com/cursor/plugins/tree/main/pstack)
(MIT, by Lauren Tan / poteto), originally a Cursor plugin. The entry point is
`poteto-mode`, a router that matches a task to a playbook and drives the other
skills (`how`, `why`, `architect`, `arena`, `swarm`, `interrogate`,
`figure-it-out`, `reflect`, `blast-radius`, `recall`, `show-me-your-work`,
`no-comments`, `technical-writing`, `automate-me`, `create-verification-skill`,
`maintain-verification-skill`, `typescript-best-practices`). The 21 principles
live in `skills/poteto-mode/references/principles/`.

What changed from upstream:

- Everything Cursor-specific (the `Task` tool, model slugs, `~/.cursor` rules,
  cursor-team-kit skills) is replaced by one adapter,
  `skills/poteto-mode/references/harness.md`, which maps abstract delegation onto
  Claude Code (native subagents + `codex exec` for OpenAI models) and Codex
  (`codex exec` children + `claude -p` for Claude models).
- Model routing reads `~/.agents/pstack-models.md` (role → engine). Run
  `/setup-pstack` to regenerate it. Multi-model review panels stay genuinely
  multi-model in both harnesses via the two CLIs.
- `bro`, `unslop`, `tdd`, and `teach` are not ported; this repo / the installed
  skill set already has equivalents.

Upstream license is preserved at `skills/poteto-mode/LICENSE`.
