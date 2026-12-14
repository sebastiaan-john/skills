# pstack per-role engine choices, installed to ~/.agents/pstack-models.md.
# Engine syntax: claude:<model> | codex:<model> | antigravity:<model> | inherit | other, optional effort suffix (high).
# 'inherit' keeps the session model. 'other' selects the first default worker on another provider.
# Runner panels are comma-separated lists, one delegate per entry. The cross-judge pool lists options for one judge.
default workers: claude:opus, codex:gpt-6.1-sol, antigravity:gemini-4-neon
swarm workers: claude:opus
review lanes: claude:opus
review panel: codex:gpt-6.1-sol
council members: claude:opus(high), codex:gpt-6.3-astra(high), antigravity:gemini-4-neon(high)
arena runners: claude:opus, codex:gpt-6.1-sol, antigravity:gemini-4-neon
architect runners: claude:opus, codex:gpt-6.1-sol, antigravity:gemini-4-neon
arena cross-judge pool: claude:fable-5-2, codex:gpt-6.3-astra(medium)
