# Optional dependencies

Pstack's core workflow uses the bundled skills and the current harness. Missing optional tools should not turn ordinary implementation into a setup project.

| Capability | Preferred path | Fallback |
|---|---|---|
| Delegation | Native harness agents; configured cross-provider CLI when needed | Work in the lead agent and state any missing independent verification. Never label a same-model fallback as cross-model review. |
| Model selection | Explicit user or `~/.agents/pstack-models.md` choices | The routing table in `harness.md`: the lead keeps coupled work, fan-out workers run Sonnet or Opus under Fable and Luna under Astra. Do not install or authenticate a provider merely to satisfy a default. |
| Test-first bug fix | `tdd` with the project's test command | Write a focused failing test, observe the expected failure, fix, then rerun. |
| Explanation/teaching | `how`, `why`, or `teach` | Explain directly from relevant evidence. |
| Visual options | Isolated static artifacts, available preview or local server | Return local files and preview instructions. Hosting requires authorization. No `html-communication` dependency. |
| Browser verification | Claude Code uses Browserbase through `browse`; Codex uses its native browser when available | Claude may delegate computer use to Codex when needed. Never substitute Claude Code web/Chrome integration for Browserbase. If neither approved path is available, report the limit. |
| Feature verification | Existing project harness or verification skill | Make the smallest relevant check. Create a reusable skill only when requested or justified by the task. |
| PR delivery | Existing Git hosting integration or `gh` | Finish and report the local result if access is unavailable. |
| Stack landing | Plain Git and GitHub; Graphite only when the repo already uses it | Land one verified PR at a time per `../playbooks/shipping.md`. |
| Later monitoring | Native scheduling/wakeup tools | Stay in-session if appropriate, or report that continued monitoring needs a supported mechanism. Do not claim a shell job guarantees a later wakeup. |

Discover optional skills from the current harness catalog before reading them. A matching name does not establish matching behavior. Do not silently install dependencies, change model settings, or repair unrelated skills. Continue the authorized task with available capabilities and report material limits.
