"""Git pre-push hook: refuses a push that uses the repository as image hosting.
That is a `pr-assets` branch, or any ref whose whole tree is images and videos.
Images that ship with an app pass, because their tree also holds code. Runs from
the global git config, so it covers every agent and leaves repo hooks in place."""
import os
import subprocess
import sys

MEDIA = {
    ".avif", ".gif", ".heic", ".jpeg", ".jpg", ".mov", ".mp4", ".png", ".svg", ".webm", ".webp",
}


def is_image_host(commit: str, remote_ref: str) -> bool:
    if remote_ref.startswith("refs/heads/pr-assets"):
        return True
    tree = subprocess.run(
        ["git", "ls-tree", "-r", "-z", "--name-only", commit],
        capture_output=True, text=True, errors="replace",
    )
    paths = [path for path in tree.stdout.split("\0") if path]
    return bool(paths) and all(os.path.splitext(path)[1].lower() in MEDIA for path in paths)


def main() -> int:
    for line in sys.stdin:
        _, commit, remote_ref, _ = line.rsplit(maxsplit=3)
        if set(commit) == {"0"}:
            continue
        if is_image_host(commit, remote_ref):
            sys.stderr.write(
                f"Blocked: {remote_ref} only stores images. Do not host screenshots in a git "
                "repository. Attach them to the PR: "
                "`gh pr edit <number> --attach './after.png#Alt text'` "
                "(`gh pr create`, `gh pr comment` and `gh issue create` take --attach too).\n"
            )
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
