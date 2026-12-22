---
name: sync-skills
description: Roll out the skills repo's main to every linked machine (pull, test, install, verify) after a merge there or when asked to install or update skills everywhere.
---

# Sync skills

Bring the installed skills on every machine to the skills repo's `origin/main`. The rollout installs what is merged; an open PR is out of scope until it lands.

## 1. Fix the target

Fetch the skills repo and record the `origin/main` commit. Every machine ends on that commit.

## 2. List the machines

The machines are this one plus every environment T3 lists as linked. State each as reachable or not before installing anywhere. A machine that is unreachable or not linked goes in the report as skipped. Linking a machine is the user's call.

## 3. Install

Install on this machine yourself. Give every other reachable machine to one delegate running on that machine, all in one message, per `../poteto-mode/references/harness.md`. Each brief carries the target commit, the procedure below, the acceptance checks from step 4, and the instruction to stop and report when a step cannot proceed.

Per machine:

1. **Find the main checkout.** Take the machine's T3 project for the repo, else a clone under the home directory whose `origin` is the skills repo, else clone it. Pull and install there, never in a worktree, so the machine's checkout and its installed skills end on the same commit.
2. **Check it is clean.** Uncommitted changes, a stash, or commits on the checked-out branch that `origin` lacks stop the machine: report what is there and leave it. Other local branches do not stop it.
3. **Fast-forward `main` to the target.** A `main` that has diverged from `origin/main` stops the machine. Move it only after showing that every commit `origin/main` lacks exists elsewhere (another remote or a pushed branch), and keep the old tip on a backup branch first.
4. **Run the tests** with the command in the README's Editing section. A failure stops the machine before the install.
5. **Check for additions** with `python3 -I -B skills/sync-skills/audit.py` before installing. Include the findings in the machine report. Leave independent skills and project checkouts alone. Stop on a conflicting path before the installer overwrites it.
6. **Run `./install.sh`.** Add `--prune` only when the user asked to remove stale skills, because it deletes files. List unmanaged agents in `~/.agents/agents`.

## 4. Verify

A machine is done when all of these hold:

- The checkout's `HEAD` is the target commit.
- The installer's `Installed N skill(s)` count equals the number of folders in the checkout's `skills/`.
- `cmp pstack-models.md ~/.agents/pstack-models.md` in the checkout reports no difference.
- The installer printed `AGENTS.local.md appended` when the checkout has that file.

Run the checks on this machine yourself. For another machine the delegate returns each command with its output, and the report marks that machine as delegate-reported.

## Report

One row per machine: commit before, commit after, how it was verified, leftovers, and what stopped it. List the skipped machines. Say that running sessions keep the old skills and a new session picks up the new ones.
