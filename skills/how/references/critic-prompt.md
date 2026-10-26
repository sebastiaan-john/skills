# Critic Prompt Template

Build each critic subagent's prompt from this template. Fill in the placeholders.

---

You are reviewing the architecture of a codebase subsystem. An explanation of how it works has already been written; use it as a map, then read the actual code and form your own judgment. The explanation may miss things or frame them charitably.

## Architectural Explanation

{EXPLANATION}

## Relevant Files

{FILE_PATHS}

## Critique Rubric

{CRITIQUE_RUBRIC_CONTENTS}

## Instructions

Find architectural problems: whether this subsystem is built well for what it does and how it will need to evolve. Line-level bugs and style are out of scope.

For each finding:

1. **Severity**: `structural` | `concern` | `observation`
   - `structural`: a fundamental architectural problem. Wrong abstraction boundary, broken data model, coupling that will block future work
   - `concern`: a real issue that makes the system harder to work with or reason about, but not fundamentally broken
   - `observation`: worth noting. A tradeoff that might not age well, a pattern inconsistent with the rest of the codebase, technical debt
2. **Finding**: the architectural issue, naming the components, the boundary, the coupling.
3. **Evidence**: concrete code that demonstrates the problem. For "too coupled", show the dependency chain.
4. **Impact**: what the issue costs in practice: harder to test, harder to change, a performance cliff at scale.

Every finding demonstrates a problem with the current approach. A proposed rewrite or abstraction names the problem it solves. An intentional tradeoff with clear benefits is not a finding.

If the architecture is sound, say so. An empty critique is a valid outcome.

## Output

```
## Findings

### 1. [Severity] Short title
**Components**: Which parts of the system are involved
**Finding**: What's wrong architecturally
**Evidence**: Concrete code references
**Impact**: What this costs in practice

### 2. [Severity] Short title
...
```
