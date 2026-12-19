# UI lane

Does the changed interface work for every user in every state, and does it feel right? Worst-case content (overflow strings, zero and hundreds of items, 320px containers) belongs to the `break` lane; this lane judges craft, accessibility, and motion.

Read `~/.agents/skills/interface/references/review.md`, Part 1, and follow its review order, severity scale, blockers on sight, and the incomplete-change checklist under "Hold the change to its intent". Cite exact values and rule IDs from the files it points to. When the repository installs Jakub Krehel's `better-*` skills (`.agents/skills/better-interface` or `.claude/skills/better-interface`), take accessibility, layout, typography, color, and writing rules and their detection tables from those, and keep `interface` for motion.

Check reuse in the diff even if the screen looks right. Trace each new layout, composed control and local style override to the closest shipped equivalent. For a duplicate, cite both implementations and a caller, show how the existing API or a small extension covers the requirement, and identify any behavior lost. Block new duplicates and overrides that bypass the product’s design system. Respect explicit redesign requests and genuine gaps. Similar appearance alone proves nothing.

Drive the revision under review and capture screenshots of the states you judge:

- Use the project's verification skill (`verify-<app>`) or the user's running dev server only when it serves that revision.
- Otherwise launch the app in the isolated checkout the lead gave you, with its own ports and backend deployment. Confirm that the checkout includes the revision and any local changes in scope before rendering.
- Without either, say which states you could not reach.
