# skills

Personal [Agent Skills](https://vercel.com/docs/agent-resources/skills) for Claude Code, kept in one repo and installed into your home directory with a single script.

## How it works

The install follows the two-tier pattern Vercel uses for agent resources:

```
this repo/<name>/SKILL.md
        │  copy
        ▼
~/.agents/skills/<name>          ← the real files (source of truth on disk)
        ▲  symlink
        │  ../../.agents/skills/<name>
~/.claude/skills/<name>          ← what Claude Code actually reads
```

- **`~/.agents/skills/`** holds the real skill folders. Keeping them here (rather than
  directly in `~/.claude`) means any agent — Claude Code, Cursor, Codex — can point at
  the same single source.
- **`~/.claude/skills/`** contains *relative* symlinks (`../../.agents/skills/<name>`)
  into that source. Claude Code discovers skills from this directory. The link is
  relative so it keeps working if your home directory moves.

Each skill is just a folder with a `SKILL.md` (plus any extra files it needs, e.g.
`agents/`). The script auto-discovers every folder containing a `SKILL.md`, so adding a
new skill is nothing more than creating a new folder here and re-running the install.

## Usage

```bash
./install.sh            # install / sync every skill in this repo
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

1. Create `./<name>/SKILL.md` with front matter:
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
