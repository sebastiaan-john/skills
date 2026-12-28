#!/usr/bin/env bash
# Install this repository's skills, agents, shared instructions, model routing, and the heavy queue.
# Usage: ./install.sh [--prune]
# --prune removes only previously recorded owned skills and agents no longer provided.
# SKILLS_INSTALL_ROOT selects an isolated destination; the default is $HOME.
# Existing files at symlink destinations are saved as <file>.bak.
# A gitignored AGENTS.local.md or CLAUDE.local.md is appended to the installed copy.
# It is read from the main checkout, so an install from a worktree appends it too.

set -euo pipefail

PRUNE=0
for arg in "$@"; do
  case "$arg" in
    --prune) PRUNE=1 ;;
    -h|--help)
      sed -n '2,/^$/s/^# \{0,1\}//p' "$0"
      exit 0 ;;
    *) echo "unknown option: $arg (try --help)" >&2; exit 2 ;;
  esac
done

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# Gitignored files exist only in the main checkout, which owns the shared .git directory.
# A copy that merely sits inside some other repository keeps its own files.
LOCAL_DIR="$REPO_DIR"
if [ "$(git -C "$REPO_DIR" rev-parse --show-toplevel 2>/dev/null)" = "$(cd "$REPO_DIR" && pwd -P)" ] \
  && git_common="$(git -C "$REPO_DIR" rev-parse --path-format=absolute --git-common-dir 2>/dev/null)" \
  && [ "$(basename "$git_common")" = ".git" ]; then
  LOCAL_DIR="$(dirname "$git_common")"
fi
INSTALL_ROOT="${SKILLS_INSTALL_ROOT:-$HOME}"
AGENTS_HOME="$INSTALL_ROOT/.agents"
AGENTS_DIR="$AGENTS_HOME/skills"
CLAUDE_DIR="$INSTALL_ROOT/.claude/skills"
CODEX_DIR="$INSTALL_ROOT/.codex/skills"
GEMINI_DIR="$INSTALL_ROOT/.gemini/config/skills"
AGENT_DEFS_DIR="$AGENTS_HOME/agents"
CLAUDE_AGENTS_DIR="$INSTALL_ROOT/.claude/agents"
LOCKFILE="$AGENTS_HOME/.skill-lock.json"
OWNED_FILE="$AGENTS_HOME/.skills-repo-owned"
OWNED_AGENTS_FILE="$AGENTS_HOME/.skills-repo-owned-agents"

mkdir -p "$AGENTS_DIR" "$CLAUDE_DIR" "$CODEX_DIR" "$GEMINI_DIR" "$AGENT_DEFS_DIR" "$CLAUDE_AGENTS_DIR"

# Prints the names recorded in an ownership file, space-separated. A name that could leave its directory is an error.
read_owned() {
  local file="$1" kind="$2" name names=" "
  if [ -f "$file" ]; then
    while IFS= read -r name || [ -n "$name" ]; do
      case "$name" in
        ''|.|..|*[!a-zA-Z0-9._-]*) echo "invalid owned $kind name: $name" >&2; return 1 ;;
      esac
      names="$names$name "
    done < "$file"
  fi
  printf '%s' "$names"
}

write_owned() {
  local file="$1" name sorted tmp
  shift
  sorted="$(for name in "$@"; do echo "$name"; done | LC_ALL=C sort -u)"
  tmp="$(mktemp "$file.XXXXXX")"
  if [ -n "$sorted" ]; then echo "$sorted" > "$tmp"; fi
  mv "$tmp" "$file"
}

previous_names="$(read_owned "$OWNED_FILE" skill)"
previous_agents="$(read_owned "$OWNED_AGENTS_FILE" agent)"

repo_names=" "
copied=0
for skill_md in "$REPO_DIR"/skills/*/SKILL.md; do
  [ -e "$skill_md" ] || continue
  src="$(dirname "$skill_md")"
  name="$(basename "$src")"
  dest="$AGENTS_DIR/$name"
  link="$CLAUDE_DIR/$name"
  repo_names="$repo_names$name "

  if command -v rsync >/dev/null 2>&1; then
    rsync -a --delete "$src/" "$dest/"
  else
    rm -rf "$dest"
    cp -R "$src" "$dest"
  fi

  rm -rf "$link" "$CODEX_DIR/$name" "$GEMINI_DIR/$name"
  ln -s "../../.agents/skills/$name" "$link"
  ln -s "../../.agents/skills/$name" "$CODEX_DIR/$name"
  ln -s "../../../.agents/skills/$name" "$GEMINI_DIR/$name"

  echo "  ✓ $name"
  copied=$((copied + 1))
done

repo_agents=" "
for agent_md in "$REPO_DIR"/agents/*.md; do
  [ -e "$agent_md" ] || continue
  fname="$(basename "$agent_md")"
  repo_agents="$repo_agents$fname "
  cp "$agent_md" "$AGENT_DEFS_DIR/$fname"
  rm -rf "$CLAUDE_AGENTS_DIR/$fname"
  ln -s "../../.agents/agents/$fname" "$CLAUDE_AGENTS_DIR/$fname"
  echo "  ✓ agents/$fname"
done

stage_instructions() {
  local src="$1" base local_src
  [ -e "$src" ] || return 1
  base="$(basename "$src")"
  local_src="$LOCAL_DIR/${base%.md}.local.md"
  cp "$src" "$AGENTS_HOME/$base"
  if [ -e "$local_src" ]; then
    { echo; cat "$local_src"; } >> "$AGENTS_HOME/$base"
    echo "  + $(basename "$local_src") appended"
  fi
}

link_file() {
  local name="$1" link="$2" rel="$3"
  if [ -e "$link" ] && [ ! -L "$link" ]; then
    mv "$link" "$link.bak"
    echo "  ! moved existing $link to $link.bak"
  fi
  rm -f "$link"
  ln -s "$rel" "$link"
  echo "  ✓ $name -> $link"
}

if stage_instructions "$REPO_DIR/global/AGENTS.md"; then
  link_file "AGENTS.md" "$INSTALL_ROOT/.codex/AGENTS.md"  "../.agents/AGENTS.md"
  link_file "AGENTS.md" "$INSTALL_ROOT/.gemini/AGENTS.md" "../.agents/AGENTS.md"
fi
if stage_instructions "$REPO_DIR/global/CLAUDE.md"; then
  link_file "CLAUDE.md" "$INSTALL_ROOT/.claude/CLAUDE.md" "../.agents/CLAUDE.md"
fi

if [ -e "$REPO_DIR/pstack-models.md" ]; then
  cp "$REPO_DIR/pstack-models.md" "$AGENTS_HOME/pstack-models.md"
  echo "  ✓ pstack-models.md -> $AGENTS_HOME/pstack-models.md"
fi

if [ -e "$REPO_DIR/bin/heavy" ]; then
  mkdir -p "$AGENTS_HOME/bin" "$AGENTS_HOME/hooks" "$INSTALL_ROOT/.local/bin" "$INSTALL_ROOT/.claude/hooks"
  # Replaced by rename: agents may be running the installed copy.
  cp -p "$REPO_DIR/bin/heavy" "$AGENTS_HOME/bin/.heavy.new"
  mv "$AGENTS_HOME/bin/.heavy.new" "$AGENTS_HOME/bin/heavy"
  cp "$REPO_DIR/hooks/heavy-gate.py" "$AGENTS_HOME/hooks/heavy-gate.py"
  link_file "heavy" "$INSTALL_ROOT/.local/bin/heavy" "../../.agents/bin/heavy"
  link_file "heavy-gate.py" "$INSTALL_ROOT/.claude/hooks/heavy-gate.py" "../../.agents/hooks/heavy-gate.py"
fi

if [ -e "$REPO_DIR/hooks/no-image-branches.py" ]; then
  mkdir -p "$AGENTS_HOME/hooks"
  cp "$REPO_DIR/hooks/no-image-branches.py" "$AGENTS_HOME/hooks/no-image-branches.py"
  git config --file "$INSTALL_ROOT/.gitconfig" hook.no-image-branches.command 'python3 -I "$HOME/.agents/hooks/no-image-branches.py"'
  git config --file "$INSTALL_ROOT/.gitconfig" hook.no-image-branches.event pre-push
  echo "  ✓ no-image-branches.py -> pre-push hook in $INSTALL_ROOT/.gitconfig"
fi

echo ""
echo "Installed $copied skill(s):  $REPO_DIR/skills  ->  $AGENTS_DIR  ->  $CLAUDE_DIR, $CODEX_DIR, $GEMINI_DIR"

pruned=0
if [ "$PRUNE" -eq 1 ]; then
  for name in $previous_names; do
    case "$repo_names" in *" $name "*) continue ;; esac
    if [ -f "$LOCKFILE" ] && grep -Fq "\"$name\"" "$LOCKFILE"; then continue; fi

    echo "  pruning owned skill: $name"
    rm -rf "$AGENTS_DIR/$name" "$CLAUDE_DIR/$name" "$CODEX_DIR/$name" "$GEMINI_DIR/$name"
    pruned=$((pruned + 1))
  done
  for name in $previous_agents; do
    case "$repo_agents" in *" $name "*) continue ;; esac
    echo "  pruning owned agent: $name"
    rm -f "$AGENT_DEFS_DIR/$name" "$CLAUDE_AGENTS_DIR/$name"
    pruned=$((pruned + 1))
  done
else
  repo_names="$repo_names$previous_names"
  repo_agents="$repo_agents$previous_agents"
fi

write_owned "$OWNED_FILE" $repo_names
write_owned "$OWNED_AGENTS_FILE" $repo_agents

echo "Pruned $pruned orphaned skill(s) and agent(s)."
