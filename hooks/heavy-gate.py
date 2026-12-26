"""PreToolUse hook for shell commands: refuses type checks, test runs and builds
that are not wrapped in `heavy`, the machine-wide semaphore in bin/heavy.
Matches only when the tool is in command position (start of a shell segment)
and outside quotes, so an argument, a search pattern or a backticked mention in
prose passes and a chained call is refused. Claude Code and Codex send the same
payload fields. Exit 2 blocks the call and feeds stderr back to the agent;
anything unexpected exits 0."""
import json
import re
import sys

QUOTED = re.compile(r"'[^']*'|\"(?:\\.|[^\"\\])*\"", re.S)
# Ignore data passed to cat, but keep shell scripts such as bash <<EOF visible.
HEREDOC = re.compile(
    r"""(\bcat[ \t][^\n;&|<]*<<-?[ \t]*(['"]?)(\w+)\2[^\n;&|]*\n).*?^\t*\3[ \t]*$""", re.M | re.S,
)
SEG_START = r"(?:^|[;&|({]|\$\(|\b(?:do|then|else|if|while|until)\s)\s*(?:!\s+)?"
ENV_ASSIGN = r"(?:env\s+)?(?:[A-Za-z_][A-Za-z0-9_]*=\S*\s+)*"
WRAPPERS = r"(?:timeout\s+(?:-k\s*\S+\s+|-\S+\s+)*\S+\s+|time\s+|nice\s+(?:-n\s*\d+\s+)?)*"
RUNNER = r"(?:(?:bun|bunx|npx|pnpm|pnpx|yarn|npm)\s+(?:-\S+\s+)*(?:run\s+|exec\s+|x\s+)?)?"
TOOL = r"(?:[^\s=]*/)?(?:tsc|tsgo|vitest|jest|playwright\s+test|vite\s+build|next\s+build)"
# A suffix names a part of the script, as in `test:unit`. Light parts of
# `check`, such as `check:docs`, pass.
SCRIPT = (
    r"(?:bun|pnpm|npm|yarn)\s+(?:run\s+)?"
    r"(?:(?:build|test|typecheck|type-check|tsc)(?::[\w-]+)*"
    r"|check(?::(?:fast|tests|types|static))?|lint:types)"
)
PYTHON_TEST = (
    r"(?:(?:uv\s+run|uvx)\s+(?:(?:--(?:frozen|locked|offline|no-sync|isolated|no-project)|-q"
    r"|--(?:extra|group|with|python)\s+\S+)\s+)*(?:-m\s+)?)?"
    r"(?:[^\s=]*/)?(?:pytest|python(?:3(?:\.\d+)?)?\s+(?:-[BIOSsu]+\s+)*-[BIOSsu]*m\s+(?:pytest|unittest))"
)
NATIVE = (
    r"(?:cargo\s+(?:build|test|check|clippy)|go\s+(?:build|test|vet)"
    r"|swift\s+(?:build|test)|docker\s+(?:buildx\s+)?build"
    r"|xcodebuild(?=\s[^;&|]*-scheme))"
)
HEAVY = re.compile(
    SEG_START + ENV_ASSIGN + WRAPPERS
    + "(?P<core>" + SCRIPT + "|" + RUNNER + TOOL + "|" + PYTHON_TEST + "|" + NATIVE + ")"
    + r"(?=$|[\s;&|)])",
    re.M,
)


def main() -> int:
    try:
        payload = json.loads(sys.stdin.read() or "{}")
    except ValueError:
        return 0
    if payload.get("tool_name") != "Bash":
        return 0
    command = payload.get("tool_input", {}).get("command")
    if not isinstance(command, str):
        return 0
    command = HEREDOC.sub(r"\1", command.replace("\\\n", ""))
    match = HEAVY.search(QUOTED.sub('""', command))
    if not match:
        return 0
    hit = match.group("core")
    sys.stderr.write(
        f"Blocked: `{hit}` is a heavy check and must run through the machine-wide "
        f"semaphore. Prefix that command with `heavy`, e.g. `heavy {hit}` "
        "(keep any cd/&& chain and env assignments; heavy goes right before the runner). heavy waits for "
        "a free slot so parallel agents cannot exhaust RAM.\n"
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
