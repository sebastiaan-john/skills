# pstack per-role engine choices, installed to ~/.agents/pstack-models.md.
# Opus 5.5, GPT-6.1 Sol, and Gemini 4 Neon do delegated work. Fable 5.2 and
# GPT-6 Astra are reserved for the one seat that gives a final verdict.
# Engine syntax: claude:<model> | codex:<model> | antigravity:<model> | inherit | other, optional effort suffix (high).
# other is the provider the lead is not on: codex:gpt-6.1-sol under Claude, claude:opus under Codex or Antigravity.
# Runner panels are comma-separated lists, one delegate per entry. The cross-judge pool lists options for one judge.
swarm workers: claude:opus
review lanes: claude:opus
review panel: codex:gpt-6.1-sol
arena runners: claude:opus, codex:gpt-6.1-sol, antigravity:gemini-4-neon
architect runners: claude:opus, codex:gpt-6.1-sol, antigravity:gemini-4-neon
arena cross-judge pool: claude:fable-5-2, codex:gpt-6-astra
