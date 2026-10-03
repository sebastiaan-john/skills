# UI lane

Does the changed interface work for every user in every state, and does it feel right? Worst-case content (overflow strings, zero and hundreds of items, 320px containers) belongs to the `break` lane; this lane judges craft, accessibility, and motion.

Read `~/.agents/skills/interface/references/review.md`, Part 1, and follow its review order and severity scale. Cite exact values and rule IDs from the files it points to.

Drive the revision under review and capture screenshots of the states you judge:

- Use the project's verification skill (`verify-<app>`) or the user's running dev server only when it serves that revision.
- Otherwise launch the app in the isolated checkout the lead gave you, with its own ports and backend deployment. Check out the brief's head SHA there. For a working-tree review, also apply `git diff --binary HEAD` from the lead's repository and copy the files `git ls-files --others --exclude-standard` lists.
- Without either, say which states you could not reach.
