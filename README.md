# Skills

Personal skills, agent definitions, and shared instructions for T3 Code and its Claude, Codex, and Antigravity providers. One entry point for implementation (`poteto-mode`), one skill per distinct job, and no two skills competing for the same trigger.

## Layout

| Path | Purpose |
|---|---|
| `AGENTS.md` | Working agreement shared across providers. |
| `CLAUDE.md` | Imports AGENTS.md and adds Claude-specific notes. |
| `pstack-models.md` | Per-role model routing, installed to `~/.agents/pstack-models.md`. |
| `AGENTS.local.md` | Gitignored. Machine addresses, connection names, anything private. The installer appends it to the installed copy, reading it from the main checkout when run from a worktree. |
| `skills/<name>/SKILL.md` | One skill with a one-line trigger description. |
| `skills/<name>/references/` | Supporting material read only when the task needs it. |
| `agents/` | The pstack implementation delegate. |
| `install.sh`, `tests/` | Installer and its isolated tests. |
| `LICENSE` | MIT license for this repository. |
| `LICENSES.md` | Attribution for skills adapted from other authors. |

## Install

```bash
./install.sh            # sync skills, agents, and instructions
./install.sh --prune    # also remove skills this repo used to own
SKILLS_INSTALL_ROOT=/tmp/stage ./install.sh   # stage without touching ~
```

Skills land in `~/.agents/skills/<name>` with links from `~/.claude/skills`, `~/.codex/skills`, and `~/.gemini/config/skills`. T3 Code's Claude and Antigravity providers read `~/.claude/skills` and `~/.gemini/config/skills` rather than `~/.agents/skills`, so the links are what make the skills visible there. Instructions land in `~/.agents/AGENTS.md` and `~/.agents/CLAUDE.md`, linked from `~/.codex/AGENTS.md`, `~/.gemini/AGENTS.md`, and `~/.claude/CLAUDE.md`. The installer records the names it owns in `~/.agents/.skills-repo-owned`; `--prune` removes only names it recorded earlier and no longer provides, and leaves skills claimed in `.skill-lock.json` alone. When upgrading from a version that provided `technical-writing`, use `./install.sh --prune` to remove the old skill now covered by `unslop`. Start a new harness session after installing.

`AGENTS.md` and `CLAUDE.md` are my own working agreement, written in the first person. Installing them makes them your global instructions and moves any existing `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, or `~/.gemini/AGENTS.md` to `.bak`. Fork the repo and rewrite both files first, or copy only the skills you want from `skills/`.

## The stack

| Job | Skill |
|---|---|
| Implementation lifecycle | `poteto-mode` (features and playbooks for bug fix, perf, refactor, large change, prototype, merge conflicts, PR prep, babysit, shipping, autonomous run, handoff, session pickup) |
| Understanding | `how`, `why`, `research`, `recall`, `explain` (ground-up lesson on any topic), `explainer-video` (narrated Manim video of a PR, issue, or answer) |
| Design before code | `architect`, `grilling` (with a `grill-with-docs` entry point), `codebase-design`, `domain-modeling` (owns `GLOSSARY.md`), `improve-codebase-architecture`, `setup-ts-deep-modules` (enforces deep-module boundaries with `dependency-cruiser`) |
| Debugging | `tdd`, `diagnosing-bugs` |
| Review | `review` (one reviewer across relevant lanes, specialists for specific risks, optional `fix` and explicit `panel`), `simplify`, `zero-tech-debt` (manual shortcut to rework a change from its intended end state), `correct` (make a repeated mistake impossible) |
| Parallel work | `swarm`, `arena`, `council` (ask three providers the same question with `/council`, or say "ask the council" for independent advice or a scored code review) |
| Verification | `create-verification-skill` (drive the app and prove a feature), `create-formal-verification-skill` (check one property over every order or input, where tests rarely reach) |
| Continuity | `catch-up` (say "catch me up" to check whether an old thread still needs work and update its branch), `handoff`, `show-me-your-work` |
| Interface | `interface` (build, polish, review, audit, motion, gestures, color, landing pages, build from a design) |
| Writing | `unslop` (including technical writing), `clarify`, `unlecture` (cut lectures, invented restrictions, CYA friction, and decorative eyebrows across copy, UI, prompts, and skills), `writing-for-agents` (skills, instruction files, pointed-at docs), `bro` (plain explanations on request) |
| Language and framework | `typescript-best-practices`, `vercel-react-best-practices`, `vercel-composition-patterns` (rule sources; `review`'s `react` lane applies them to diffs) |
| Tools and config | `browse` (local headless browser for proof screenshots), `wizard` (bash walkthrough for steps only a human can do), `setup-pstack`, `reflect`, `sync-skills` (roll out merged skills to every linked machine) |

Project-specific skills (Clerk, a repo's verification skill) belong in that project's `.claude/skills`, not here.

## Models

The session model leads the task and handles tightly coupled work itself. For independent tasks, `pstack-models.md` lists the models for each role. The installer copies it to `~/.agents/`. Use `setup-pstack` to change those choices. The arena picks the first judge on a different provider from the lead. See `skills/poteto-mode/references/harness.md` for role selection and isolation.

`AGENTS.md` (Proof) sets the browser policy: `browse` runs a local headless Chrome, and nothing here uses Browserbase's cloud.

## Editing

Edit the source here, then install. `writing-for-agents` holds the writing rules. A new skill needs frontmatter with `name` and a short `description`, and any referenced files. For a manual-only skill, Claude and Antigravity use `disable-model-invocation: true`, and Codex uses `agents/openai.yaml` with `policy.allow_implicit_invocation: false`.

```bash
python3 -B -m unittest discover -s tests -v
bash -n install.sh
```

The PR watcher keeps its own package and tests in `skills/poteto-mode/scripts/`.

## Upstream

Pstack is adapted from [Lauren Tan / poteto's Cursor plugin](https://github.com/cursor/plugins/tree/main/pstack) under MIT. Other adapted skills are credited in `LICENSES.md`.
