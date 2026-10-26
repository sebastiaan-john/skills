# pstack per-role engine choices, installed to ~/.agents/pstack-models.md.
# Opus 5.5 and GPT-6.1 Sol do every delegated job. Fable 5.1 and GPT-6 Astra
# are reserved for the one seat that gives a final verdict.
# Engine syntax: claude:<model> | codex:<model> | inherit | other, optional effort suffix (high).
# other is the provider the lead is not on: codex:gpt-6.1-sol under Claude, claude:opus under Codex.
# Panels are comma-separated lists, one delegate per entry.
swarm workers: claude:opus
how explorer: claude:opus
why investigators: claude:opus
review lanes: other
review panel: inherit
arena runners: claude:opus, codex:gpt-6.1-sol
architect runners: claude:opus, codex:gpt-6.1-sol
arena cross-judge pool: claude:fable, codex:gpt-6-astra
