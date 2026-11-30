from pathlib import Path
import re
import unittest

REPO = Path(__file__).resolve().parents[1]
SKILLS = sorted(path.parent for path in (REPO / "skills").glob("*/SKILL.md"))
# Skills copied whole from another author keep their own layout and links.
VENDORED = {"vercel-react-best-practices", "vercel-composition-patterns"}

FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
# A pointer from one skill's file into another folder, such as
# `../poteto-mode/references/harness.md`, backticked or as a Markdown link.
CROSS_FOLDER_POINTER = re.compile(r"(?:`|\]\()((?:\.\./)+[\w./-]+\.\w+)(?:`|\)|#)")


def frontmatter(skill):
    """The top-level frontmatter fields; a folded value keeps its first line."""
    match = FRONTMATTER.match((skill / "SKILL.md").read_text())
    fields = {}
    key = None
    for line in match.group(1).splitlines() if match else []:
        if line.startswith(" "):
            if key and not fields[key]:
                fields[key] = line.strip()
            continue
        key, _, value = line.partition(":")
        fields[key] = value.strip()
    return fields


class SkillsTest(unittest.TestCase):
    def test_each_skill_is_named_after_its_folder_and_described(self):
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                fields = frontmatter(skill)
                self.assertEqual(fields.get("name"), skill.name)
                self.assertTrue(fields.get("description"))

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
