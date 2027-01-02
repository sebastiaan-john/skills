---
name: verify-app-foundation
description: Verify the shared web app foundation when scaffolding an app, changing account or workspace behavior, auditing drift, or migrating the shell to TanStack Start.
---

# Verify the app foundation

For a new app or a full audit, run every applicable journey. For a change, follow the affected behavior through the UI, server and background jobs. Use [examples from five apps](references/examples.md) for runnable checks and gaps the suites can miss.

## Set up

Record `git rev-parse HEAD` and `git status --short`. Trace the switcher, account menu and settings to their server checks. Look for stable person and workspace IDs, an explicit owner and one membership authority. Find how copies stay current. Account for pinned owners, locked email and personal workspaces.

Use the project's `verify-<app>` skill for launch, selectors and cleanup. Otherwise use the `browse` skill with `--local` on the existing app. Confirm the build, origin, identity and backend. Keep writes, deliveries and jobs on isolated test targets. When blocked, run real handlers in memory and report the missing coverage.

Use separate owner and member sessions. Give the member access to two workspaces with distinct records A1, A2 and B1, B2. Keep B as a control. Start each destructive journey with fresh fixtures.

## Drive the journeys

1. **Access removal.** As the member, read and edit A2 and keep a live list open. Downgrade, then remove them in A. After each change, repeat the calls with the original credentials. Lost permissions must disappear from the UI, subscription and server responses. Check B still works. For provider-managed membership, remove upstream with owner sessions closed. Withhold one event and verify automatic reconciliation. Check open assignments, mentions and queued recipients at dispatch. Preserve authorship history.
2. **Account.** Follow a protected link through sign-in. Before joining, check how to create or join a workspace. Reach profile, supported security controls, sessions, connected apps and sign-out with and without membership. Change a verified address after joining. Check access follows the person or document the restriction. Sign out in another tab and check Back cannot reveal private data.
3. **People.** As each role, compare permitted settings actions and visible directory fields with server decisions. Try a new address, an existing user and delivery failure. Distinguish saved access from mail delivery. For links, exercise wrong identity, acceptance before the inviter returns, reuse, resend, expiry and revoke. Check seat counts. Try leaving as the last manager, then hand over where supported and verify the landing page.
4. **Switching.** Open A2, then B2, then reopen A. Expect A2 for remembered selections. Repeat after A2 disappears and as another person. Check explicit links in two tabs, reload, history and a linked settings dialog. Switch mid-edit with a delayed A response. Inspect the destination list, URL, first paint, cache and next save. Drop stale IDs and filters. A's draft and late response must never appear in B. An unavailable link must never silently retarget an action.
5. **Deletion.** Separate leaving, workspace deletion and personal deletion, including provider-initiated deletion. Compare confirmation, impact, blockers and recovery text with server behavior. Check reads, jobs and credentials immediately, on either side of the stated deadline and once erasure starts. Restore only what policy permits. Explicitly revoked keys stay revoked. Retry interrupted purges across stores and verify B and previously deleted children stay unchanged.
6. **Shell.** Compare with an existing caller of the shared shell and Fluid controls. Run the project's UI guardrails. Reload after collapsing the sidebar and choosing Light, Dark and System. Check keyboard shortcuts inside editors and dialogs, mobile drawer dismissal, focus return, reduced motion and retry after a failed read.

Where present, trace one real product event through its worker, audit history and failure recovery. Check who owns keys, usage and charges across a switch. Verify scope, last use and disconnect with a cached client through an outage and recovery. Check export isolation, link expiry and retention against the product's promises.

## Framework migrations

For TanStack Start migrations, preserve identity, data ownership, hosting and client contracts. Compare old and candidate builds with identical roles, hosts and fixtures. Inventory URLs from rewrites, redirects and callers as well as routes. Compare signed-out, forbidden and authorized responses before hydration, including method, status, headers, cookies, body and caching. Exercise nested reloads, a server function, OAuth returns, public handlers, static assets and error reporting. On Vercel, verify packaged Nitro output on an isolated preview. Separate existing failures from regressions.

## Evidence

Report one row per scenario with actor, scope, command or route, expected result, observed result and proof. Label browser, provider, in-memory and source evidence separately. Pair redacted screenshots with the observed server effects. Compare the same views against production when available. Mark unverified steps with the missing prerequisite and explain policy exceptions. Stop only processes and sessions you started. Keep proof outside the checkout.
