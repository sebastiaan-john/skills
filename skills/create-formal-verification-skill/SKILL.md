---
name: create-formal-verification-skill
description: Generate a project skill that checks one property of the costliest code over every order of steps or every input, with a model checker, a verifier, or generated-input tests. Use for /create-formal-verification-skill.
disable-model-invocation: true
---

# Create a formal verification skill

A test checks the cases someone thought to write. Formal verification checks every case in a stated scope: every order of steps in a model, every input up to a bound, or every input. Find the part of the repo where that matters most, verify one property of it, and leave a project-local skill (`.agents/skills/verify-<area>/`) that lets the next agent check a change against that property. Write that skill for an agent who reads it cold, mid-change. The user must be able to trust the result without learning the verification language.

## 1. Choose the target from the code

Answer from the codebase, and ask the user only what you cannot observe. Start from an area or bug the user named.

A good target is a promise the code makes, where a break harms users and tests rarely reach the case that breaks it: overlapping retries, a lease that expires mid-write, a refund that can run twice, a state change that arrives out of order. Past fixes are the map: several fix commits on one lifecycle name the target. Choose the strongest target, even when another is easier to verify.

## 2. Let the question choose the tool

Pick the tool that answers the question at the lowest cost, and tell the user why.

- **Can events happen in a bad order?** A model checker over a small model of the design. TLA+ is the default in any language.
- **Does the code behave for every input?** A verifier that runs on the code (memory safety, overflow, a data-structure invariant).
- **No verifier runs on this language.** Say so, and test the real code with generated inputs: a property-based test that draws random sequences of the real entry points and asserts the property after each step. Drive the real code, never a hand-written model of it.
- **Must it hold at every size?** A proof, where a bound is not enough.

Prefer a tool the repo's developers can install and run with one command.

## 3. What makes it good

- **True to the code.** Every part of the model, proof, or generator points at code a reviewer can open. One indivisible step in the verification is one indivisible step in the code. Names come from this repo.
- **Able to fail.** Show each property failing on a broken variant of the code it guards: a removed check, a reordered step, or a past fix reverted. A check never seen failing proves nothing.
- **Findings stay findings.** When the current code breaks the property, report the counterexample in the code's terms. Keep the property and the model as stated, and leave product code alone unless the user asks.
- **Honest about scope.** Say what is verified, under which bounds and assumptions, and what is left out. A pass covers the model or the bound.
- **Readable without the tool.** State the property and the harm in one plain sentence each. Tell a counterexample as a short numbered sequence of steps in product words.
- **Cheap to rerun.** One command, a pinned tool version, and a run short enough to use on every relevant change.
- **Kept in step with the code.** Record which files and functions each check covers, and the commit at which the verification last described them.

## 4. Generate the verify skill

Write the project-local skill with frontmatter that names the area and says when to use it. From the skill alone, the next agent can tell whether a change touches the verified code, run the check, tell a real bug from a modeling error, and update the verification when a change is intended. Put the coverage record and the sync commit in the skill; the sync commit moves forward only after someone confirms the verification describes the code at the new commit. Use this repo's real commands, paths, and nouns.

## 5. Prove it before you hand off

Follow the generated skill once, as the next agent would, on a scratch change that breaks the property in the real code. It must catch the break. Drop the scratch change and confirm the check is back where it started: passing, or failing only on the findings you will report. When the skill misses the break or a step does not run, fix the skill or the verification.

## 6. Keep it in step

Merges and refactors that skip the skill can leave a check passing on a description of code that is gone. To bring it back, rerun this skill against the existing one: diff the covered files from the sync commit, and update the verification from the code before rerunning, never from what makes it pass.

- **It passes.** Break the new code the way the property guards against and confirm the check still catches it.
- **It fails.** Replay the counterexample against the real code, step by step. A step that cannot happen in the code means the verification is wrong; fix it and say what was wrong. When every step can happen, it is a bug: name the commit that introduced it.

Ship verification updates in a change of their own, separate from any product fix.

**Reply:** what you verified, the tool and why, the bounds, what the check found in plain words, the command to run it, and what it does not cover.
