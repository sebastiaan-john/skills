import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


class InstallTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.repo = self.root / "repo"
        self.target = self.root / "target"
        self.repo.mkdir()
        shutil.copyfile(Path(__file__).resolve().parents[1] / "install.sh", self.repo / "install.sh")
        (self.repo / "global").mkdir()
        (self.repo / "global/AGENTS.md").write_text("Shared preferences\n")
        (self.repo / "global/CLAUDE.md").write_text("@AGENTS.md\n")
        (self.repo / "AGENTS.md").write_text("Instructions for this repo only\n")
        self.skill("example")

    def skill(self, name):
        path = self.repo / "skills" / name
        path.mkdir(parents=True)
        (path / "SKILL.md").write_text(f"---\nname: {name}\n---\nExample\n")
        return path

    def install(self, *args, check=True, checkout=None):
        return subprocess.run(
            ["bash", str((checkout or self.repo) / "install.sh"), *args],
            env={**os.environ, "GIT_CONFIG_GLOBAL": "/dev/null", "SKILLS_INSTALL_ROOT": str(self.target)},
            capture_output=True, text=True, check=check,
        )

    def test_sync_links_and_owned_removal_leave_unowned_skills_alone(self):
        unowned = self.target / ".agents/skills/independent"
        unowned.mkdir(parents=True)
        (unowned / "SKILL.md").write_text("Not managed by this repository\n")
        self.skill("current")
        self.install("--prune")
        canonical = self.target / ".agents/skills/example"
        skill_links = [
            self.target / ".claude/skills/example",
            self.target / ".codex/skills/example",
            self.target / ".gemini/config/skills/example",
        ]
        for link in skill_links:
            self.assertEqual(link.resolve(), canonical)
        self.assertEqual((self.target / ".claude/CLAUDE.md").read_text(), "@AGENTS.md\n")
        self.assertEqual((self.target / ".codex/AGENTS.md").read_text(), "Shared preferences\n")
        self.assertEqual((self.target / ".gemini/AGENTS.md").read_text(), "Shared preferences\n")

        (self.repo / "skills/example/SKILL.md").write_text("Updated\n")
        self.install()
        self.assertEqual((canonical / "SKILL.md").read_text(), "Updated\n")
        shutil.rmtree(self.repo / "skills/example")
        self.install()
        self.assertTrue(canonical.exists())
        self.install("--prune")
        self.assertFalse(canonical.exists())
        for link in skill_links:
            self.assertFalse(link.is_symlink())
        self.assertTrue((self.target / ".claude/skills/current/SKILL.md").exists())
        self.assertTrue((unowned / "SKILL.md").exists())

    def test_prune_removes_a_retired_agent_and_leaves_unowned_agents_alone(self):
        agents = self.repo / "agents"
        agents.mkdir()
        (agents / "retired.md").write_text("Retired\n")
        (agents / "current.md").write_text("Current\n")
        unowned = self.target / ".claude/agents/mine.md"
        unowned.parent.mkdir(parents=True)
        unowned.write_text("Not managed by this repository\n")
        self.install()
        installed = [self.target / ".agents/agents/retired.md", self.target / ".claude/agents/retired.md"]
        (agents / "retired.md").unlink()
        self.install()
        self.assertTrue(all(path.exists() for path in installed))
        self.install("--prune")
        self.assertFalse(any(path.exists() or path.is_symlink() for path in installed))
        self.assertTrue((self.target / ".claude/agents/current.md").exists())
        self.assertTrue(unowned.exists())

    def test_model_routing_file_is_copied_when_present(self):
        self.install()
        self.assertFalse((self.target / ".agents/pstack-models.md").exists())
        (self.repo / "pstack-models.md").write_text("swarm workers: claude:sonnet\n")
        self.install()
        self.assertEqual((self.target / ".agents/pstack-models.md").read_text(), "swarm workers: claude:sonnet\n")

    def test_local_instructions_are_appended_but_not_required(self):
        self.install()
        self.assertEqual((self.target / ".agents/CLAUDE.md").read_text(), "@AGENTS.md\n")
        (self.repo / "CLAUDE.local.md").write_text("private line\n")
        self.install()
        self.assertEqual((self.target / ".agents/CLAUDE.md").read_text(), "@AGENTS.md\n\nprivate line\n")

    def test_a_worktree_install_appends_the_main_checkout_local_instructions(self):
        """Gitignored files exist only in the main checkout, so a worktree has none to append."""
        def git(*args):
            subprocess.run(
                ["git", "-C", str(self.repo), *args],
                env={**os.environ, "GIT_CONFIG_GLOBAL": "/dev/null"},
                check=True, capture_output=True,
            )
        git("init", "-q")
        git("add", "install.sh", "global", "skills")
        git("-c", "user.name=test", "-c", "user.email=test@example.com", "-c", "commit.gpgsign=false",
            "commit", "-q", "-m", "initial")
        (self.repo / "AGENTS.local.md").write_text("private line\n")
        worktree = self.root / "worktree"
        git("worktree", "add", "-q", "--detach", str(worktree))
        for checkout in [worktree, self.repo]:
            with self.subTest(checkout=checkout.name):
                self.install(checkout=checkout)
                expected = "Shared preferences\n\nprivate line\n"
                self.assertEqual((self.target / ".agents/AGENTS.md").read_text(), expected)
                self.assertEqual((self.target / ".codex/AGENTS.md").read_text(), expected)
                self.assertEqual((self.target / ".gemini/AGENTS.md").read_text(), expected)

    def test_existing_instruction_files_are_backed_up_before_symlinking(self):
        gemini_agents = self.target / ".gemini/AGENTS.md"
        gemini_agents.parent.mkdir(parents=True)
        gemini_agents.write_text("Old local rules\n")
        self.install()
        self.assertEqual((self.target / ".gemini/AGENTS.md.bak").read_text(), "Old local rules\n")
        self.assertTrue(gemini_agents.is_symlink())
        self.assertEqual(gemini_agents.read_text(), "Shared preferences\n")

    def test_removed_skill_claimed_by_another_installer_is_preserved(self):
        self.install()
        shutil.rmtree(self.repo / "skills/example")
        (self.target / ".agents/.skill-lock.json").write_text('{"skills": {"example": {}}}\n')
        self.install("--prune")
        self.assertTrue((self.target / ".agents/skills/example/SKILL.md").exists())
        self.assertEqual((self.target / ".agents/.skills-repo-owned").read_text(), "")

    def test_invalid_ownership_record_cannot_escape_its_directory(self):
        for record, kind in [(".skills-repo-owned", "skill"), (".skills-repo-owned-agents", "agent")]:
            with self.subTest(record=record):
                self.install()
                sentinel = self.target / ".agents/preserve"
                sentinel.write_text("Keep\n")
                owned = self.target / ".agents" / record
                valid = owned.read_text()
                owned.write_text("../preserve\n")
                result = self.install("--prune", check=False)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(f"invalid owned {kind} name", result.stderr)
                self.assertEqual(sentinel.read_text(), "Keep\n")
                owned.write_text(valid)


if __name__ == "__main__":
    unittest.main()
