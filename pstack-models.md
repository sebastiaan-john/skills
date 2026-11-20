# pstack per-role engine choices, installed to ~/.agents/pstack-models.md.
# Opus 5.5 and GPT-6.2 Sol do every delegated job. Fable 5.2 and GPT-6.2 Astra
# are reserved for the one seat that gives a final verdict.
# Engine syntax: claude:<model> | codex:<model> | inherit | other, optional effort suffix (high).
# other is the provider the lead is not on: codex:gpt-6.2-sol under Claude, claude:opus under Codex.
# Runner panels are comma-separated lists, one delegate per entry. The cross-judge pool lists options for one judge.
swarm workers: claude:opus
review lanes: other
review panel: inherit
arena runners: claude:opus, codex:gpt-6.2-sol
architect runners: claude:opus, codex:gpt-6.2-sol
arena cross-judge pool: claude:fable-5-2, codex:gpt-6.2-astra
