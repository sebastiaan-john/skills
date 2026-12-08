# Bugbot triage

For the Babysit playbook's bot threads (Cursor Bugbot, GitHub code review bots, security scanners). The goal is to stop treating every comment as a required code change without ignoring the bot by default.

## Decision rubric

Classify each bot thread before acting:

- `fix`: The comment reproduces a correctness, security, privacy, data loss, auth, billing, migration, idempotency, race, or shipped-behavior failure reachable by a real caller. Prove it red first, fix it in the lowest owning PR, then reply with the commit SHA and resolve the thread.
- `dismiss`: The concern fails reproduction, depends on a contrived or unreachable input that real callers cannot produce, or matches a documented low-risk pattern below where the current code needs no change. Never dismiss a category in "Ask by default". Reply with the disproof or reason and resolve the thread.
- `ask`: The comment is novel, high-severity, security/privacy/data-related, ambiguous, or fixing it would substantially expand the PR's scope or diff. Ask the user instead of guessing.

When in doubt, ask. Skipping a noisy code-quality comment is cheap; skipping a real data or security bug is not.

## Ask by default

Never dismiss these through a pattern, even if a previous PR dismissed something similar; a human's earlier dismissal was an owner judgment call, not a skip rule:

- Security, privacy, auth, billing, data retention, training-data, and permission-boundary findings.
- High-severity findings.
- Migration, schema, idempotency, concurrency, and cross-system behavior findings.
- Comments where the suggested fix is small and clearly reduces risk without changing product intent.

## Pattern format

Append new patterns at the end of the list in this shape:

```markdown
### <short pattern name>

- Confidence: candidate | recurring | strong
- Skip when: <conditions that must be true>
- Do not skip when: <risk boundaries>
- Example signal: <phrases or code context that identify the pattern>
- Source: <PR/comment URL or short historical note>
```

Use `candidate` for one or two examples, `recurring` after multiple real dismissals, and `strong` only when the pattern is narrow, repeatedly verified, and low-risk.

## Patterns

### Intentional UI or design-system visual changes

- Confidence: candidate
- Skip when: The PR description, screenshots, design review, or nearby code makes the visual change explicit, and the bot comment only restates that a shared visual default changed.
- Do not skip when: The comment points to accessibility, focus visibility, keyboard navigation, color contrast, or a component API contract that the PR did not intentionally change.
- Example signal: Comments about focus outlines, button sizes, spacing, or shared component visual defaults where the owner replies "intentional" or "intended".

### Upstack or stack-local usage the bot cannot see

- Confidence: candidate
- Skip when: The bot flags an export, component, helper, or file as unused, and upper-stack diffs or PR context show a later PR in the stack uses it.
- Do not skip when: The current PR is not part of a stack, the symbol is public API, or the supposed upstack use cannot be verified.
- Example signal: "Exported component is never used" with a human reply like "used upstack".

### Temporary duplication during parallel implementation

- Confidence: candidate
- Skip when: The PR intentionally duplicates a small amount of code to keep a new path parallel to an old path that is being deleted, replaced, or proven out.
- Do not skip when: The duplicated code changes security, billing, data access, API behavior, or a long-lived shared abstraction would clearly reduce risk.
- Example signal: "Significant duplication" or "duplicated validation logic" where the owner explains the old path will be deleted or the duplicate is intentionally local.

### Existing framework or component invariant covers the warning

- Confidence: candidate
- Skip when: A shared component, framework contract, type invariant, or single source of truth visible in the diff or nearby code already guarantees the concern.
- Do not skip when: The invariant is assumed but not enforced, depends on timing, or crosses async/state boundaries where values can diverge.
- Example signal: A missing max-height on an inner popover when the shared popover enforces viewport bounds, or nullable values where the checked value and passed value share one source.

### Owner-declared follow-up or deferred cleanup

- Confidence: candidate
- Skip when: The PR owner explicitly says the issue is a known follow-up, the current PR does not make the behavior worse, and the comment is not about a high-risk area.
- Do not skip when: The agent is acting without owner input, the issue is medium/high severity product behavior, or deferring would merge a new regression.
- Example signal: "I'll worry about that later" or "we'll delete this eventually".

### Self-withdrawn or explicit false-positive rule comments

- Confidence: recurring
- Skip when: The comment body or a later bot reply explicitly says the finding is withdrawn, compliant, or a false positive, and the agent can verify the relevant rule locally.
- Do not skip when: The only evidence is a human saying "false positive" on a high-risk issue without explanation.
- Example signal: A file-naming rule comment whose body says the file is already compliant.

### Manual reimplementations of native browser behavior

- Confidence: candidate
- Skip when: Practically never. When a diff replaces native browser behavior with a manual equivalent (native sticky to JS-positioned clones, native scroll targeting to forwarded wheel/touch events, paint-order occlusion to masks/clip-path), the bot's logic-bug findings against that code have been consistently legitimate.
- Do not skip when: The finding concerns event-forwarding gaps (wheel deltaMode, touch pans, scroll-chaining at edges, tap slop), mask/clip hit-testing divergence, or observer-vs-React state timing races in such code. Default to fix.
- Example signal: "masks do not affect hit-testing", "overlay blocks wheel scroll", "ignores deltaMode", "runs in the IntersectionObserver callback before React applies state".
- Source: one sticky-occlusion PR with six bot passes and roughly eighteen findings, every one fixed.

### Contract-test drift claims: run the test first

- Confidence: candidate
- Skip when: Never skip the verification; it costs one command. When a PR ships a contract test that pins documentation prose (regexes over a SKILL.md, a snapshot of doc wording) and the bot claims the test and the doc disagree, run that test on the PR tip before classifying. A red run confirms the claim; a green run is the disproof for the dismissal reply.
- Do not skip when: n/a, since this is a verification shortcut. The three-pass stop rule does not skip running an existing contract test: prose-pinning tests drift because earlier fix rounds edit the prose.
- Example signal: "Contract test omits the pre-fix wait" on a PR whose earlier fix commits reworded the pinned passage.
- Source: one prose-pinning PR where the claim was real on pass 7 of 8.

### Stale security-review finding already fixed later in the same PR

- Confidence: candidate
- Skip when: An agentic security review claims a missing authz or validation call, and the PR tip clearly includes that exact gate (with tests), typically added in a hardening commit after the review ran.
- Do not skip when: The cited helper is a no-op for the principal under discussion, the check runs after the side effect it guards, or coverage for the claimed principal is missing.
- Example signal: A HIGH "missing authorization check" finding while the exact guard is already called before the side effect on the tip.
- Source: one webhook-endpoint PR whose hardening commit postdated the review run.

### Widening a deliberately narrow error condition would mask the real error

- Confidence: candidate
- Skip when: The finding asks to broaden a narrow error condition (a specific `errno`, error code, or status class) into a catch-all, and that narrowness encodes a real distinction. The canonical shape is a dependency fallback gated on `ENOENT`: "binary is not installed" differs from "the command ran and failed". Retrying on any non-zero exit would re-run a legitimate failure (not found, expired auth, network) against the fallback and report the fallback's error instead of the true one.
- Do not skip when: The narrow condition misses a case in the same category (another "binary unusable" errno such as `EACCES`, another transport-level failure), the unhandled path loses data or leaves partial state, or the retry is idempotent and still surfaces the original error.
- Example signal: "only retries when X fails with ENOENT … never tries the fallback even when a working Y exists", on code whose fallback exists for a missing dependency rather than a failed operation.
- Source: one CLI-rename PR.
