# Sentry Error History

Sentry is the archive of things that went wrong. For defensive, corrective, or error-handling code, it often holds the direct motivation: the exceptions, stack traces, and frequencies that pushed someone to add a check, catch, retry, or fallback. Issues carry counts, first/last-seen timestamps, affected releases, and comments; events carry stack traces, tags, and breadcrumbs; releases tie versions to fixes.

Its most valuable signal is **temporal correlation**: "issue X was created 2024-01-02, peaked at 500 events/day, stopped appearing after release v2.14.0 on 2024-01-15, the release that shipped the defensive check."

## How to search it

Use the Sentry MCP.

1. **Orient.** If you don't know the organization and project slug: `find_organizations`, `find_projects`.
2. **Search for issues related to the target** with `search_issues` (natural language, e.g., "errors in PaymentService timeout"). Good query components: exception class names the target handles, the target's function or class name, error message strings it checks for, its file path.
3. **Narrow by release and time window** with `search_issue_events` (filter by release, time, environment, trace ID, tags) and `get_issue_tag_values` (distribution across versions, users, environments). For a suspected issue, check:
   - **First seen.** When did the error start appearing?
   - **Last seen.** When did it stop? Does it line up with the target's ship date?
   - **Affected releases.** Which versions saw it? Which was the fix?
   - **Frequency trajectory.** Did it spike, then get resolved?
4. **Pull the full event** with `get_sentry_resource` (a Sentry URL or type+ID). Does the stack trace pass through the target code? Do the tags and breadcrumbs match the conditions the target defends against?
5. **Check releases near the target** with `find_releases` around the target's commit date, and cross-reference the release version with the PR's merge date.
6. **Use Seer sparingly.** `analyze_issue_with_seer` produces AI root-cause analyses: a hypothesis generator, never primary evidence. It can sound confident and be wrong; base claims on the actual events, stack traces, and timestamps.

## What good evidence looks like here

- An issue first seen shortly before the target's PR and last seen shortly after
- Stack traces that pass through or land on the target function, showing the exact failure mode being defended against
- A comment on the issue from the PR author describing the fix
- The target's PR description or commit message referencing a Sentry issue URL or ID
- High event counts that stop after the release containing the target

## Common pitfalls

- **Grouping drift.** Refactors or renames can move the "same" error to a new issue ID. If an issue ends abruptly, check for new issues immediately after.
- **Noisy release correlation.** A release contains many commits; another change in v2.14.0 may be the real fix. Cross-reference the target's exact commit.
- **Silent fixes.** The error may have stopped because upstream changed. Correlation suggests the fix; it doesn't prove it.
- **Resolved != fixed.** Issues can be marked "resolved" by hand with no code change. Treat `resolved` as a human marker.
- **Sampling.** Aggressive sampling makes common errors look rare. Note the gap when unsure.

## What to return

Per issue, beyond the excerpt, location, author, and date: issue ID, title, and link; project and organization; first/last-seen timestamps and how they line up with the target's ship date; event count and sampling rate if known; affected releases; a short stack-trace excerpt showing relevance to the target; any author comments or resolution notes.
