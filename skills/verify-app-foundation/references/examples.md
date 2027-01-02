# Checks from existing apps

Run commands from the matching repository root with its locked dependencies. Inspect what each test exercises at the current revision. If it moved, follow the handler to its current callers and tests.

| App | Starting check | What to verify beyond it |
|---|---|---|
| Deploy | `heavy bun test tests/permissions.test.ts tests/workspaces.test.ts` covers scoped reads and workspace ID reuse. | With the same dashboard identity, call `api.control.list` before and after the owner calls `api.registry.removeGrant`. Confirm the grant is gone, A refuses the old read and B still returns its service. Check the pinned owner separately. |
| Mailkamer | `heavy bun run test:convex tests/convex/team.test.ts --no-cache` exercises invitation and membership changes with provider doubles. | Switch from the second newsletter of one team to the second of another and back. Reload, then repeat with the first selection removed. Check the draft's real team and newsletter after saving. |
| MarkResolved | `heavy bun run test convex/governance/workspaceDeletion.test.ts --no-cache` exercises restore and batched erasure with isolated storage responses. | Try restore after the scheduled time but before the sweep. Compare the UI promise with the result. Separately, remove a Clerk member without opening Members and inspect pending notification recipients. |
| Logboek | Select project A2 and staging, then B2 and production, then reopen A from the switcher. | Confirm both selections return. Check a missing project, a second person in the same browser and a verified address change with the subject held fixed. The storage suites write to ClickHouse, so verify isolation before using them. |
| Sceneform | `heavy bun run test --run convex/apiUserKeys.test.ts --no-cache` checks two people's keys and usage. | Switch between owned and invited workspaces. Check the displayed owner and payer against the account that supplies the key list and usage. No paid generation is needed to inspect existing usage. |

For framework parity, pick inputs from the clients that depend on the surface. In Deploy, use an isolated worker to fetch `/workers/source` and compare the archive's SHA-256 with the release digest. In MarkResolved, check legacy console redirects and consent headers separately from the embedded messenger on two origins. In Mailkamer, check app, site and custom archive hosts, old tracking links, webhook forwarding to a test receiver and publication cache refresh.
