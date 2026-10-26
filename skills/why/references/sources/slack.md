# Slack Conversations

Slack is often where the real decisions on smaller changes got made: design threads, incident channels, reviewer questions answered by the author, post-merge reconsiderations. It is also the most ephemeral source: threads get deleted, channels archived, and DMs are usually unsearchable.

## How to search it

Slack MCP tools vary. Inspect the available Slack MCP's tool schema first; it may require `mcp_auth`. If authentication fails, stop and report Slack as unsearchable rather than producing findings.

1. **Author-bounded search.** Messages from the PR author around the PR merge date. Limits scope dramatically and often hits gold.
2. **Keyword search for the feature name and key symbols.** Include misspellings and casual phrasings.
3. **PR URL search.** Search for the PR URL (or just `/pull/<number>`); PRs are often linked when reviewed or discussed.
4. **Error string search.** If the code handles a specific error, search for the error string. Incident threads often surface.
5. **Channel-scoped search.** Narrow to likely channels:
   - `#eng-*`. Engineering discussions
   - `#proj-*`. Project channels
   - `#incident-*` / `#sev-*`. Incident channels
   - Team-specific channels for the owning team
   - Design review channels
6. **Thread traversal.** Fetch the whole thread for every relevant message. The decision often lives in the replies, and a lone message often reads differently out of context.

## What good evidence looks like here

- A thread where tradeoffs were explicitly debated ("I was going to use A but B is better because...")
- An incident channel message describing the bug the code prevents
- A question from a reviewer and an authoritative answer from the author or lead
- A reference to a meeting where a decision was made
- A message from a product manager or customer-facing engineer explaining a customer ask

## Common pitfalls

- **Retention cliffs.** Very old messages may be gone. If nothing turns up before a certain date, note the cliff.
- **Jokes as "decisions."** "Lol just do the thing" isn't a decision, even if it preceded the commit. Look for considered discussion.

## What to return

Per thread, beyond the excerpt, location, author, and date: channel, permalink or thread ID, participants, the discussion's date range, and the thread or incident it belonged to.
