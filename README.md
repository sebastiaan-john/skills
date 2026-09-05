# Skills

Personal skills, agent definitions, and shared instructions for Claude Code and Codex. Pstack carries nontrivial implementation through design, coding, review, verification, and PR delivery. Ordinary edits and questions can stay in one agent.

## Repository layout

| Path | Purpose |
|---|---|
| `AGENTS.md` | Shared preferences, scope, sparse comments, verification, and delivery boundaries. |
| `CLAUDE.md` | Imports AGENTS.md and adds Claude-specific capability notes. |
| `skills/<name>/SKILL.md` | One skill entry point with a short trigger description. |
| `skills/<name>/references/` | Supporting examples and specialist procedures, read when needed. |
| `agents/` | Pstack implementation delegate and a read-only comment reviewer. |
| `install.sh` | Copies this repository into the selected installation root. |
| `tests/test_install.py` | Isolated tests of installation, ownership, and pruning. |

See [the prompting update](docs/prompting-update.md) for the design decisions and validation limits of the current revision.

## Installation

```bash
./install.sh
./install.sh --prune
./install.sh --help
```

The default destination is your home directory. Skills are mirrored into `~/.agents/skills/<name>`, which Codex discovers directly. The installer creates relative links from `~/.claude/skills/<name>` and retains links from `~/.codex/skills/<name>` for existing installations. Avoid installing another copy of the same skill through a second source.

Agent definitions are copied into `~/.agents/agents/` and linked from `~/.claude/agents/`. Codex delegates can read the same definitions by path when the current harness does not register them as agent types.

Shared instructions are copied together into `~/.agents/AGENTS.md` and `~/.agents/CLAUDE.md`. The installer links the former from `~/.codex/AGENTS.md` and the latter from `~/.claude/CLAUDE.md`. Existing regular instruction files at those link locations are moved to `<file>.bak`.

Installation mirrors the repository's skill names, including removal of stale files within those skill folders. It does not activate edits until you run the installer. Start a new harness session to pick up the installed instructions.

### Pruning ownership

The installer records installed skill names in `~/.agents/.skills-repo-owned`. `--prune` removes only names previously recorded there and no longer provided by this repository. Skills claimed in `.skill-lock.json` are preserved and released from this installer's ownership.

The first run after upgrading records current names. It cannot identify removed skills from installations that predate the ownership record, so it leaves those alone. A normal install preserves ownership of removed names until a later prune. This avoids treating every untracked global skill as an orphan.

To stage installation without changing your active setup:

```bash
SKILLS_INSTALL_ROOT=/tmp/skills-stage ./install.sh
```

This writes the same `.agents`, `.claude`, and `.codex` layout beneath the selected directory. Use a disposable directory when testing pruning.

## Pstack workflow

The entry point is [poteto-mode](skills/poteto-mode/SKILL.md). Its default implementation path is:

1. Understand the affected behavior and choose a suitable design.
2. Implement coherent units, delegating independent work when useful.
3. Review correctness, complexity, scope, and excessive comments.
4. Verify the changed behavior and relevant checks.
5. Commit, open a real PR, and drive it to merge-ready when delivery includes a PR.

A local-only request, a design checkpoint, a read-only investigation, or another explicit stopping point takes precedence. Merging and deployment need separate authorization. Pstack does not automatically send messages, create unrelated tickets, repair other skills, or start extra PRs.

Architecture comparisons, adversarial review, broad exploration, and long-running programs remain available. They are selected for a task that needs them rather than added to every change. The 21 principle documents remain as optional rationale under `skills/poteto-mode/references/principles/`.

### Models and tools

[The harness adapter](skills/poteto-mode/references/harness.md) owns delegation mechanics. Ordinary Claude delegates use Opus 5 for cost control; Fable is reserved for the hardest work. Ordinary Codex delegates inherit the current model. Cross-provider work can use the relevant CLI. Explicit role overrides live in `~/.agents/pstack-models.md`; `/setup-pstack` changes them when requested and validates access without assuming an installed CLI can run every model.

`claude:default` and `codex:default` explicitly select the provider CLI's configured default, with no model flag. The ordinary Claude delegate default is `claude:opus`, not `claude:default`, because the CLI default may be Fable. They are routing values, not model IDs. Explicit model assignments must be accepted by the selected tool or CLI. Do not treat repeated aliases as different models in a comparison.

Claude Code keeps Browserbase through `browse` as its browser route and never uses Claude's web/Chrome integration. Codex can use its own native browser. Claude can delegate computer use to Codex where those capabilities are needed.

[Optional dependencies](skills/poteto-mode/references/dependencies.md) have explicit fallbacks. Test-first fixes do not require an external `tdd` skill, explanations do not require `teach`, and visual options do not require `html-communication`. Use existing project verification before creating a new permanent verification skill.

[Shipping](skills/poteto-mode/playbooks/shipping.md) distinguishes Graphite-managed stacks from independent GitHub PRs and plain Git stacks. The specialized Autopilot workflows require Graphite. Plain stacks land one verified root at a time; child PRs must not be armed for auto-merge against their parent branches.

### Skill invocation

`unslop` retains its complete original style and applies to every prose surface, including replies, comments, documentation, and agent instructions. Load it once and keep using it while writing; it is not limited to explicit editing requests.

Keep other descriptions short and specific about when a skill applies. Place long examples in references. The harness loads metadata before choosing relevant skill bodies; disk size is not the startup context size.

For a deliberately manual skill, Claude uses `disable-model-invocation: true` in frontmatter. Codex uses a separate `agents/openai.yaml` policy:

```yaml
policy:
  allow_implicit_invocation: false
```

Use these controls according to the intended workflow and account for any scheduled use. Pstack remains available for nontrivial implementation under the shared working agreement; this update does not disable it globally. `bro` and `zero-tech-debt` retain their manual intent in both harnesses.

## Editing and verification

Edit the repository source, review the diff, and install only when you want the changes in your active setup. New skill folders need valid frontmatter with a name and a short description, plus any referenced files.

Run the installer tests without writing to your active installation:

```bash
python3 -B -m unittest discover -s tests -v
bash -n install.sh
```

The PR watcher and orchestration helpers keep their own package and tests in `skills/poteto-mode/scripts/`. Their implementation is separate from the prompt changes.

## Upstream

Pstack is adapted from [Lauren Tan / poteto's Cursor plugin](https://github.com/cursor/plugins/tree/main/pstack). This repository keeps a shared harness adapter and optional role configuration for Claude Code and Codex. Preserve the [upstream MIT license](skills/poteto-mode/LICENSE) when changing the port.
