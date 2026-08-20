#!/usr/bin/env bash
#
# install.sh — publish the skills in this repo the way Vercel's agent-resources
# work (https://vercel.com/docs/agent-resources/skills):
#
#   1. copy each ./skills/<name> into  ~/.agents/skills/<name>   (the real files)
#   2. symlink it from  ~/.claude/skills/<name> -> ../../.agents/skills/<name>
#             and from  ~/.codex/skills/<name>  -> ../../.agents/skills/<name>
#
# Claude Code reads ~/.claude/skills and Codex reads ~/.codex/skills; keeping
# the real files in ~/.agents makes them shareable across agents from a single
# source. Agent definitions in ./agents/*.md are installed the same way into
# ~/.agents/agents with symlinks from ~/.claude/agents (Claude Code only).
#
# Global instructions are published the same way:
#   ./AGENTS.md  -> ~/.agents/AGENTS.md  <- ~/.codex/AGENTS.md   (Codex)
#   ./CLAUDE.md  -> ~/.agents/CLAUDE.md  <- ~/.claude/CLAUDE.md  (Claude Code)
# CLAUDE.md is just "@AGENTS.md", so AGENTS.md is the single source of truth.
# An existing regular file at a link location is moved aside to <file>.bak.
#
# Idempotent: re-running syncs the latest content and repairs any broken links.
#
# Usage:
#   ./install.sh            install / sync skills, agents and global instructions
#   ./install.sh --prune    also remove home skills that this repo no longer has

set -euo pipefail

PRUNE=0
for arg in "$@"; do
  case "$arg" in
    --prune) PRUNE=1 ;;
    -h|--help)
      grep '^#' "$0" | sed 's/^# \{0,1\}//'
      exit 0 ;;
    *) echo "unknown option: $arg (try --help)" >&2; exit 2 ;;
  esac
done

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AGENTS_HOME="$HOME/.agents"
AGENTS_DIR="$AGENTS_HOME/skills"
CLAUDE_DIR="$HOME/.claude/skills"
CODEX_DIR="$HOME/.codex/skills"
AGENT_DEFS_DIR="$HOME/.agents/agents"
CLAUDE_AGENTS_DIR="$HOME/.claude/agents"
LOCKFILE="$HOME/.agents/.skill-lock.json"

mkdir -p "$AGENTS_DIR" "$CLAUDE_DIR" "$CODEX_DIR" "$AGENT_DEFS_DIR" "$CLAUDE_AGENTS_DIR"

# Collect the skill names this repo provides (any dir containing SKILL.md).
repo_names=" "
copied=0
for skill_md in "$REPO_DIR"/skills/*/SKILL.md; do
  [ -e "$skill_md" ] || continue
  src="$(dirname "$skill_md")"
  name="$(basename "$src")"
  dest="$AGENTS_DIR/$name"
  link="$CLAUDE_DIR/$name"
  repo_names="$repo_names$name "

  # 1. Copy the skill into ~/.agents/skills (mirror exactly, drop stale files).
  if command -v rsync >/dev/null 2>&1; then
    rsync -a --delete "$src/" "$dest/"
  else
    rm -rf "$dest"
    cp -R "$src" "$dest"
  fi

  # 2. Point ~/.claude/skills/<name> and ~/.codex/skills/<name> at it with
  #    relative symlinks. From inside either skills dir, ../../ resolves to $HOME.
  rm -rf "$link" "$CODEX_DIR/$name"
  ln -s "../../.agents/skills/$name" "$link"
  ln -s "../../.agents/skills/$name" "$CODEX_DIR/$name"

  echo "  ✓ $name"
  copied=$((copied + 1))
done

# Agent definitions (Claude Code subagents): ./agents/*.md -> ~/.agents/agents,
# symlinked from ~/.claude/agents. Codex has no agents dir; CLI-bridged
# delegates read these files by path instead.
for agent_md in "$REPO_DIR"/agents/*.md; do
  [ -e "$agent_md" ] || continue
  fname="$(basename "$agent_md")"
  cp "$agent_md" "$AGENT_DEFS_DIR/$fname"
  rm -rf "$CLAUDE_AGENTS_DIR/$fname"
  ln -s "../../.agents/agents/$fname" "$CLAUDE_AGENTS_DIR/$fname"
  echo "  ✓ agents/$fname"
done

# Global instructions: ./AGENTS.md and ./CLAUDE.md -> ~/.agents, symlinked from
# ~/.codex/AGENTS.md and ~/.claude/CLAUDE.md. A regular file already at the
# link location (e.g. a hand-written ~/.codex/AGENTS.md) is kept as <file>.bak.
link_instructions() {
  local src="$1" link="$2" rel="$3"
  [ -e "$src" ] || return 0
  cp "$src" "$AGENTS_HOME/$(basename "$src")"
  if [ -e "$link" ] && [ ! -L "$link" ]; then
    mv "$link" "$link.bak"
    echo "  ! moved existing $link to $link.bak"
  fi
  rm -f "$link"
  ln -s "$rel" "$link"
  echo "  ✓ $(basename "$src") -> $link"
}
link_instructions "$REPO_DIR/AGENTS.md" "$HOME/.codex/AGENTS.md"  "../.agents/AGENTS.md"
link_instructions "$REPO_DIR/CLAUDE.md" "$HOME/.claude/CLAUDE.md" "../.agents/CLAUDE.md"

echo ""
echo "Installed $copied skill(s):  $REPO_DIR/skills  ->  $AGENTS_DIR  ->  $CLAUDE_DIR"

# --prune: drop home skills this repo no longer provides. Skills tracked in the
# .skill-lock.json (installed by another source, e.g. mattpocock/skills) are
# never touched — we only remove orphans left behind by a previous run of this
# script.
[ "$PRUNE" -eq 1 ] || exit 0

pruned=0
for dest in "$AGENTS_DIR"/*/; do
  [ -d "$dest" ] || continue
  name="$(basename "$dest")"

  # Keep: still provided by this repo.
  case "$repo_names" in *" $name "*) continue ;; esac
  # Keep: managed by another installer (name appears in the lockfile).
  if [ -f "$LOCKFILE" ] && grep -q "\"$name\"" "$LOCKFILE"; then continue; fi

  rm -rf "$AGENTS_DIR/$name" "$CLAUDE_DIR/$name" "$CODEX_DIR/$name"
  echo "  ✗ pruned $name"
  pruned=$((pruned + 1))
done

echo "Pruned $pruned orphaned skill(s)."
