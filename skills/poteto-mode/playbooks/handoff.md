### Handoff

Stop cleanly and leave a note a fresh agent can resume from. For "handoff", "pause", going offline, a harness restart, or imminent context compaction. On "keep going" or "going to bed, keep going", do not pause; that is Autonomous run.

1. Stop at a safe boundary. Finish or back out of the current atomic step, start nothing new, and cancel nested delegates. Do not open a PR or push to pause unless one was already out.
2. Make the work durable. Commit uncommitted edits as one `wip:` commit on the current branch. If the tree is broken, say so in one line of the commit body.
3. Write the handoff document to the OS temp directory, not the workspace: `$TMPDIR`, else `/tmp`, and `%TEMP%` on Windows, resolved the same way every run. Cover intent, what was done and what is verified, current state (branch, commits, whether the tree is clean), next steps, key files, gotchas, and which skills the next agent should load. Reference specs, plans, ADRs, issues, and diffs by path or URL rather than copying them. Redact secrets and personal data. If the user said what the next session is for, shape the document around that. If a `show-me-your-work` trail exists, point at it. For multi-session research, the repo's research doc (under `docs/research/`) is the resume medium: update it in place with everything tried and the current state, and point the handoff at it.

**Reply:** the document path, where you stopped, what is on disk versus still in your head, and the first action on resume. Resume is the Session pickup playbook reading this note.
