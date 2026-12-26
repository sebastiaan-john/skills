import json
from pathlib import Path
import subprocess
import sys
import unittest

GATE = Path(__file__).resolve().parents[1] / "hooks/heavy-gate.py"

BLOCKED = [
    "bun tsc > /tmp/tsc3.log 2>&1; echo tsc $?",
    'cd "/Volumes/My Disk/x" && bun tsc',
    "NODE_ENV=test timeout 600 bunx vitest run src/foo",
    "bun run build",
    "./node_modules/.bin/tsc -p .",
    "git pull && pnpm test",
    "echo start\nbun tsc",
    "bun run check:fast",
    "bun run check:tests",
    "bun lint:types",
    "bun tsc:convex",
    "bunx --bun vitest run",
    "npx -y vitest run",
    "timeout -k 5 600 bun tsc",
    "env CI=1 bun tsc",
    "for d in a b; do bun tsc; done",
    "if ! bun tsc; then echo no; fi",
    "xcodebuild test -scheme App",
    "cargo build --release",
    "go test ./...",
    "python3 -B -m unittest discover -s tests -v",
    "cd app && PYTHONDONTWRITEBYTECODE=1 uv run --frozen pytest -q",
    "python3 -m pytest -q tests",
    "uv run --extra dev pytest -q",
    "uvx pytest",
    "uv run -m pytest",
    "uv run --python 3.12 pytest",
    "uv run --with pytest pytest -q",
    "bash <<'END'\npytest\nEND",
    "cat <<'END' | sh\npytest\nEND",
    "python3 -Bm unittest",
    "docker buildx build .",
]
ALLOWED = [
    "cd x && heavy bun tsc",
    "cd x && NODE_ENV=test heavy bunx vitest run",
    "heavy bun run check:fast",
    "grep -rn tsc src | head",
    "cat /tmp/tsc3.log; grep error /tmp/tsc3.log",
    "grep -E 'lint|tsc|vitest' package.json",
    'rg "a|bun tsc" docs',
    "dir=node_modules/@scope/vitest; ls $dir",
    "bun run lint",
    "bun run check:docs",
    "xcodebuild -version",
    "go env GOPATH",
    "heavy python3 -B -m unittest discover -s tests",
    "heavy uv run --frozen pytest -q",
    "python3 -m json.tool",
    "uv run --with pytest python report.py",
    "cat <<EOF > requirements.txt\npytest\nEOF",
    "pip install " + "\\\n" + "pytest",
    "cat > notes.md <<'EOF'\nOne session ran `bun tsc` plus vitest; use `cd x && heavy bun tsc`.\nEOF",
    "ls",
]


class HeavyGateTest(unittest.TestCase):
    def gate(self, command):
        payload = {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": command}}
        return subprocess.run(
            [sys.executable, "-I", str(GATE)], input=json.dumps(payload), capture_output=True, text=True
        ).returncode

    def test_unwrapped_heavy_commands_are_blocked(self):
        for command in BLOCKED:
            with self.subTest(command):
                self.assertEqual(self.gate(command), 2)

    def test_wrapped_and_light_commands_pass(self):
        for command in ALLOWED:
            with self.subTest(command):
                self.assertEqual(self.gate(command), 0)


if __name__ == "__main__":
    unittest.main()
