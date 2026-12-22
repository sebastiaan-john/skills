"""Report independent skills and marketplace installs without loading their code."""

from pathlib import Path


home = Path.home().resolve()
shared = home / ".agents/skills"
record = shared.parent / ".skills-repo-owned"
owned = set(record.read_text().splitlines()) if record.is_file() else set()
source = Path(__file__).resolve().parents[1]
names = owned if source == shared else {p.parent.name for p in source.glob("*/SKILL.md")}
conflicts = []

for root in (shared, home / ".claude/skills", home / ".codex/skills", home / ".gemini/config/skills"):
    if root.is_symlink():
        conflicts.append(root)
        continue
    if not root.is_dir():
        continue
    for path in sorted(root.iterdir()):
        if path.name == ".DS_Store" or path == home / ".codex/skills/.system":
            continue
        if path.name not in names:
            print("Unmanaged skill", path)
        elif root == shared:
            if path.name not in owned or path.is_symlink() or not path.is_dir():
                conflicts.append(path)
        elif not path.is_symlink() or path.resolve() != shared / path.name:
            conflicts.append(path)

for pattern in (
    ".agents/.skill-lock.json",
    "Developer/*/skills-lock.json",
    "Developer/*/.*/worktrees/*/skills-lock.json",
    ".t3/worktrees/*/skills-lock.json",
    ".t3/worktrees/*/*/skills-lock.json",
):
    for path in sorted(home.glob(pattern)):
        print("Skill lockfile", path)

for path in conflicts:
    print("Conflicting skill path", path)
if conflicts:
    raise SystemExit(1)
