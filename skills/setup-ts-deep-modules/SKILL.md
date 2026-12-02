---
name: setup-ts-deep-modules
description: Wire dependency-cruiser into a TypeScript repo so each package is a deep module, with implementation hidden in subfolders and reachable only through its entry-point files.
disable-model-invocation: true
---

# Setup TS Deep Modules

Make every package in this repo a **deep module**: substantial behavior behind a small interface. A package's public surface is its **entry points** (the files at the package root), and everything in its subfolders is hidden. This skill installs [dependency-cruiser](https://github.com/sverweij/dependency-cruiser) and the rules that make the entry points the only way in, then proves the rules fail on a violation.

For the vocabulary (deep module, interface, seam, depth), load `codebase-design` and use its language throughout.

## The shape this enforces

```
src/packages/
  <name>/
    index.ts        # entry point (public): import this from outside
    client.ts       # another entry point; packages may expose several
    lib/            # implementation: hidden from outside, free to import each other
    tests/          # co-located tests and fixtures (a subfolder, so private)
```

The public surface is the package's **root files**, not one designated `index.ts`. By convention implementation lives in `lib/` and tests in `tests/`, giving every package the same two-folder shape. The rule itself is general: *anything* in *any* subfolder is private, so adding a folder needs no config change.

Five rules, all `error`:

1. **Entry-point boundary from app**: code outside packages may import only a package's entry points (its root files), never anything in its subfolders.
2. **Entry-point boundary across packages**: a package's own files import each other freely, and reach other packages only through their entry points.
3. **Tests through the entry points**: files under `<pkg>/tests/` may import any package's entry points and their own `tests/` fixtures, never any package's subfolder internals (not even their own). Integration tests across packages are fine; deep imports are not.
4. **Private test fixtures**: `<pkg>/tests/` is reachable only from tests.
5. **No cycles**: no dependency cycles.

**Entry points, not a barrel.** Because the public surface is *every* root file, a package can expose several small entry points (`index.ts`, `client.ts`, `server.ts`) instead of funneling everything through one giant `index.ts`. Barrel files that re-export a whole subtree are discouraged; keep entry points small and hide implementation in subfolders.

Layering (which packages may depend on which) is a separate concern and stays as a commented stub in the config for this repo to fill in.

## Steps

### 1. Detect the environment

- **Package manager**: `bun.lock` or `bun.lockb` means bun, `pnpm-lock.yaml` means pnpm, `yarn.lock` means yarn, else npm. Use it for every command below (`bunx`/`pnpm`/`yarn`/`npm run`).
- **Packages root**: if `src/` exists use `src/packages`, else `packages`. Confirm the choice with the user if the repo already has another convention.
- **Existing config**: check for a `.dependency-cruiser.*` file. If one exists, do **not** overwrite it: merge the five rules and options in, and report what you added.

Done when package manager, packages root, and existing-config status are known.

### 2. Install dependency-cruiser

Install `dependency-cruiser` as a devDependency with the detected package manager.

Done when `dependency-cruiser` is in `devDependencies`.

### 3. Write the config

Copy [`dependency-cruiser.config.cjs`](./dependency-cruiser.config.cjs) to the repo root as `.dependency-cruiser.cjs`. Set `PACKAGES_ROOT` to the root detected in step 1. The rules are path-depth based and extension-agnostic, so nothing else needs adapting.

Done when `.dependency-cruiser.cjs` exists with the right `PACKAGES_ROOT` and all five forbidden rules.

### 4. Wire it into the checks

- Add a `lint:boundaries` script: `depcruise <packages-root>` (or `depcruise src`).
- Fold it into the repo's umbrella check command, the one that already runs typecheck (such as `check`, `ci`, or `validate`). Do **not** touch `tsconfig` or add path aliases.
- If there is no umbrella script, add `lint:boundaries` and tell the user to add it to CI.

Done when `lint:boundaries` exists and runs as part of the same command as typecheck.

### 5. Scaffold the example package

Create a committed `<packages-root>/example/` as a copy-me template:

- `index.ts`: an entry point exporting one function that delegates to an internal file (so the package is visibly *deep*, not a pass-through).
- `lib/impl.ts`: an internal file in a subfolder, imported by `index.ts`, not reachable from outside.
- `tests/example.test.ts`: imports **only** `../index` (an entry point) and asserts against the public function.

Tell the user this is a starter template to copy or delete.

Done when the example package exists, exposes its behavior through a root entry point, and hides `impl` in a subfolder.

### 6. Prove the rules bite

A config that does not fail on a violation is worthless.

1. Run `lint:boundaries`. It must **pass** on the clean example.
2. Temporarily add a deep import to `tests/example.test.ts` (for example `import { thing } from "../lib/impl"`). Run `lint:boundaries` again; it must **fail** with `tests-through-entrypoints`.
3. Revert the deep import. Run once more; it must **pass**.

Done when you have observed pass, fail on the deep import, and pass again. If step 2 does not fail, fix the wiring before finishing.

### 7. Document the convention

Write `<packages-root>/README.md` covering the `<packages-root>/<name>/` layout (entry points at the root, `lib/` for implementation, `tests/` for tests), "import only through a package's entry points (its root files)", and how to run `lint:boundaries`. Explicitly discourage barrel files: expose several small entry points instead of re-exporting a whole subtree through one index. Keep it to the copy-me tree plus one short paragraph per rule.

Add a one-line context pointer to it from the repo's agent instructions (`AGENTS.md` or `CLAUDE.md`, creating `AGENTS.md` if neither exists), such as: `Packages are deep modules: see [src/packages/README.md](./src/packages/README.md) before adding or importing one.`

Done when `<packages-root>/README.md` exists, discourages barrels, and the repo's agent-instructions file links to it.

## Notes

- The config's `$1` back-references (dependency-cruiser's group matching) let a package reach its own internals while outsiders cannot. Do not flatten them into per-package rules.
- Public versus private is decided by **depth**: a package's root files are entry points; anything in a subfolder is private. Any new subfolder is private without editing the config, and adding an entry point is adding a root file.
- Packages are **flat**: one tier of immediate children under the root. Internals may nest arbitrarily; a package may not contain another package.
- Use `.cjs` (not `.js`) so `module.exports` works in `"type": "module"` repos.
