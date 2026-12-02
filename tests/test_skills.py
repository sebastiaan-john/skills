from pathlib import Path
import re
import unittest

REPO = Path(__file__).resolve().parents[1]
SKILLS = sorted(path.parent for path in (REPO / "skills").glob("*/SKILL.md"))
# Skills copied whole from another author keep their own layout and links.
VENDORED = {"vercel-react-best-practices", "vercel-composition-patterns"}

FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", re.S)
YAML_BLOCK_HEADER = re.compile(r"^[|>][+-]?[1-9]?$")
YAML_INDICATOR_PREFIX = tuple("[{*&!%@`?,")
# A pointer from one skill's file into another folder, such as
# `../poteto-mode/references/harness.md`, backticked or as a Markdown link.
CROSS_FOLDER_POINTER = re.compile(r"(?:`|\]\()((?:\.\./)+[\w./-]+\.\w+)(?:`|\)|#)")


def _check_scalar(key, value):
    if value[0] in ("'", '"'):
        quote = value[0]
        if len(value) < 2 or not value.endswith(quote):
            raise ValueError(f"{key}: unclosed {quote} quote")
        if quote == '"' and re.search(r'(?<!\\)"', value[1:-1]):
            raise ValueError(f"{key}: unescaped quote inside double-quoted value")
        return value[1:-1]
    if YAML_BLOCK_HEADER.match(value):
        return ""
    if value.startswith(YAML_INDICATOR_PREFIX) or value.startswith(("- ", ": ", "#")):
        raise ValueError(f"{key}: quote value starting with YAML indicator {value[0]!r}")
    if ": " in value or value.endswith(":"):
        raise ValueError(f"{key}: quote value containing ': ' or trailing ':'")
    return value


def parse_frontmatter(text):
    """Parse SKILL.md YAML frontmatter strictly without third-party packages."""
    match = FRONTMATTER.match(text)
    if not match:
        raise ValueError("missing YAML frontmatter delimited by ---")
    block = match.group(1)
    fields = {}
    key = None
    in_block_scalar = False
    nested_map = False
    for raw in block.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw[0] in (" ", "\t"):
            if key is None:
                raise ValueError(f"indented line before any key: {raw!r}")
            stripped = raw.strip()
            if in_block_scalar:
                fields[key] = f"{fields[key]} {stripped}".strip()
                continue
            if re.match(r"^[A-Za-z0-9_.-]+:\s*", stripped) and (nested_map or not fields[key]):
                nested_map = True
                sub_key, _, sub_val = stripped.partition(":")
                if sub_val.strip():
                    _check_scalar(f"{key}.{sub_key.strip()}", sub_val.strip())
                continue
            if nested_map:
                raise ValueError(f"{key}: invalid nested mapping line {raw!r}")
            cleaned = _check_scalar(key, stripped)
            fields[key] = f"{fields[key]} {cleaned}".strip()
            continue
        if ":" not in raw:
            raise ValueError(f"expected 'key: value', got {raw!r}")
        key, _, rest = raw.partition(":")
        key = key.strip()
        if not key or key in fields:
            raise ValueError(f"invalid or duplicate key {key!r}")
        value = rest.strip()
        in_block_scalar = bool(value and YAML_BLOCK_HEADER.match(value))
        nested_map = False
        fields[key] = _check_scalar(key, value) if value else ""
    return fields


def frontmatter(skill):
    return parse_frontmatter((skill / "SKILL.md").read_text())


class SkillsTest(unittest.TestCase):
    def test_each_skill_is_named_after_its_folder_and_described(self):
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                fields = frontmatter(skill)
                self.assertEqual(fields.get("name"), skill.name)
                self.assertTrue(fields.get("description"))

    def test_frontmatter_parser_rejects_broken_yaml(self):
        bad_cases = [
            "---\nname: demo\ndescription: A tool: with unquoted colon\n---\n",
            "---\nname: demo\ndescription: [unquoted, indicator]\n---\n",
            "---\nname: demo\nname: demo\ndescription: duplicate\n---\n",
            "---\nname: demo\ndescription: \"unclosed\n---\n",
            "no frontmatter at all\n",
        ]
        for case in bad_cases:
            with self.subTest(case=case):
                with self.assertRaises(ValueError):
                    parse_frontmatter(case)
        good = parse_frontmatter('---\nname: demo\ndescription: "A tool: quoted colon"\n---\n')
        self.assertEqual(good["description"], "A tool: quoted colon")

    def test_a_manual_skill_is_manual_under_all_providers(self):
        """Claude and Antigravity read `disable-model-invocation`; Codex reads the policy file."""
        for skill in SKILLS:
            if frontmatter(skill).get("disable-model-invocation") != "true":
                continue
            with self.subTest(skill=skill.name):
                policy = skill / "agents" / "openai.yaml"
                self.assertTrue(
                    policy.is_file() and "allow_implicit_invocation: false" in policy.read_text(),
                    f"{skill.name} sets disable-model-invocation, so Codex needs "
                    f"skills/{skill.name}/agents/openai.yaml with policy.allow_implicit_invocation: false",
                )

    def test_a_pointer_into_another_folder_resolves(self):
        """Deleting or merging a skill must not leave another skill pointing at it."""
        for document in sorted((REPO / "skills").rglob("*.md")):
            if document.relative_to(REPO / "skills").parts[0] in VENDORED:
                continue
            for pointer in CROSS_FOLDER_POINTER.findall(document.read_text()):
                with self.subTest(document=str(document.relative_to(REPO)), pointer=pointer):
                    self.assertTrue(
                        (document.parent / pointer).exists(),
                        f"{pointer} does not exist; update the pointer or restore its target",
                    )


if __name__ == "__main__":
    unittest.main()
