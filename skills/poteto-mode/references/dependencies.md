# Optional dependencies

Pstack's core workflow uses the bundled skills and the current harness. Missing optional tools should not turn ordinary implementation into a setup project.

| Capability | Preferred path | Fallback |
|---|---|---|
| Delegation | Native harness agents; configured cross-provider CLI when needed | Work in the lead agent and state any missing independent verification. Never label a same-model fallback as cross-model review. |
| Model selection | Explicit user or `~/.agents/pstack-models.md` choices | Opus 5 for ordinary Claude delegates; inheritance for ordinary Codex delegates. Reserve Fable for the hardest work. Do not install/authenticate a provider merely to satisfy a default. |
| Test-first bug fix | Existing project test command; optional installed `tdd` skill | Write a focused failing test, observe the expected failure, fix, then rerun. No external skill is required. |
| Explanation/teaching | Bundled `how` or `why` | Explain directly from relevant evidence. An installed `teach` skill is not assumed equivalent. |
| Visual options | Isolated static artifacts, available preview or local server | Return local files and preview instructions. Hosting requires authorization. No `html-communication` dependency. |
| Browser verification | Claude Code uses Browserbase through `browse`; Codex uses its native browser when available | Claude may delegate computer use to Codex when needed. Never substitute Claude Code web/Chrome integration for Browserbase. If neither approved path is available, report the limit. |
| Feature verification | Existing project harness or verification skill | Make the smallest relevant check. Create a reusable skill only when requested or justified by the task. |
| PR delivery | Existing Git hosting integration or `gh` | Finish and report the local result if access is unavailable. |
| Stack landing | Graphite only for Graphite-managed stacks | Follow the separate sequential plain-Git procedure in `../playbooks/shipping.md`. |
| Later monitoring | Native scheduling/wakeup tools | Stay in-session if appropriate, or report that continued monitoring needs a supported mechanism. Do not claim a shell job guarantees a later wakeup. |

Discover optional skills from the current harness catalog before reading them. A matching name does not establish matching behavior. Do not silently install dependencies, change model settings, or repair unrelated skills. Continue the authorized task with available capabilities and report material limits.
