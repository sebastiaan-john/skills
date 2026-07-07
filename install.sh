#!/usr/bin/env bash
#
# install.sh — publish the skills in this repo the way Vercel's agent-resources
# work (https://vercel.com/docs/agent-resources/skills):
#
#   1. copy each skill folder into  ~/.agents/skills/<name>   (the real files)
#   2. symlink it from             ~/.claude/skills/<name> -> ../../.agents/skills/<name>
#
# Claude Code reads ~/.claude/skills; keeping the real files in ~/.agents makes
# them shareable across agents (Cursor, Codex, etc.) from a single source.
#
# Idempotent: re-running syncs the latest content and repairs any broken links.
#
# Usage:
#   ./install.sh            install / sync all skills in this repo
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
AGENTS_DIR="$HOME/.agents/skills"
CLAUDE_DIR="$HOME/.claude/skills"
LOCKFILE="$HOME/.agents/.skill-lock.json"

mkdir -p "$AGENTS_DIR" "$CLAUDE_DIR"

# Collect the skill names this repo provides (any dir containing SKILL.md).
repo_names=" "
copied=0
for skill_md in "$REPO_DIR"/*/SKILL.md; do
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

  # 2. Point ~/.claude/skills/<name> at it with a relative symlink.
  #    From inside ~/.claude/skills/, ../../ resolves to $HOME.
  rm -rf "$link"
  ln -s "../../.agents/skills/$name" "$link"

  echo "  ✓ $name"
  copied=$((copied + 1))
done

echo ""
echo "Installed $copied skill(s):  $REPO_DIR  ->  $AGENTS_DIR  ->  $CLAUDE_DIR"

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

  rm -rf "$AGENTS_DIR/$name" "$CLAUDE_DIR/$name"
  echo "  ✗ pruned $name"
  pruned=$((pruned + 1))
done

echo "Pruned $pruned orphaned skill(s)."
