# Incident & Postmortem Context

A cross-cutting angle, not a separate source. Incidents often motivate defensive code ("we added this check after the X outage"), so for defensive-looking targets, hunt for incident history inside every available source:

- **Notion**: postmortems mentioning the target file, feature, or error string
- **Linear**: tickets labeled `incident`, `sev-*`, `postmortem-action-item`, `reliability`
- **Slack**: `#sev-*` and `#incident-*` channels around the dates the target code was added
- **Git**: commit messages like "fix for incident" or "add defensive check", and a "revert" followed by "re-apply with..."
- **Sentry**: issues whose first-seen/last-seen window aligns with the target's PR ship date; stack traces through the target

When you find an incident link, fetch the full postmortem: its "Action Items" section usually ties directly to code changes. Evidence is especially strong when sources corroborate each other, such as an incident ID in a Linear ticket, cited in a Notion postmortem, linked from a Slack thread that links the target PR.
