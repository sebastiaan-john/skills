---
name: domain-modeling
description: Build and sharpen a project's domain model. Use when discussing codebase terminology, or writing or editing a GLOSSARY.md.
---

# Domain Modeling

Actively build and sharpen the project's domain model as you design: challenge terms, invent edge-case scenarios, and write the glossary down the moment a term crystallises. Reading `GLOSSARY.md` for vocabulary alone does not need this skill.

## File structure

Most repos have a single context:

```
/
├── GLOSSARY.md
├── docs/
│   └── decisions.md
└── src/
```

If a `GLOSSARY-MAP.md` exists at the root, the repo has multiple contexts. The map points to where each one lives:

```
/
├── GLOSSARY-MAP.md
├── docs/
│   └── decisions.md
├── src/
│   ├── ordering/
│   │   └── GLOSSARY.md
│   └── billing/
│       └── GLOSSARY.md
```

Create files lazily: only when you have something to write. If no `GLOSSARY.md` exists, create one when the first term is resolved.

## During the session

### Challenge against the glossary

When the user uses a term that conflicts with the existing language in `GLOSSARY.md`, call it out immediately. "Your glossary defines 'cancellation' as X, but you seem to mean Y. Which is it?"

### Sharpen fuzzy language

When the user uses vague or overloaded terms, propose a precise canonical term. "You're saying 'account': do you mean the Customer or the User? Those are different things."

### Discuss concrete scenarios

When domain relationships are being discussed, stress-test them with specific scenarios. Invent scenarios that probe edge cases and force the user to be precise about the boundaries between concepts.

### Cross-reference with code

When the user states how something works, check whether the code agrees. If you find a contradiction, surface it: "Your code cancels entire Orders, but you just said partial cancellation is possible. Which is right?"

### Update GLOSSARY.md inline

When a term is resolved, update `GLOSSARY.md` right there, in the format in [GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md). Keep it a glossary and nothing else: no implementation details, spec, scratch notes, or decisions.

### Put a decision's reason where the code is

When a real trade-off is settled, write the reason in the docstring of the module that owns the decision. The options it beat go in the PR description.

A design that was rejected, or built and withdrawn, and that someone is likely to propose again gets one entry in `docs/decisions.md`: the decision in a sentence, why, and each option that lost with the reason it lost. Create the file when the first entry is needed.

Write no numbered decision record (ADR) per decision. A record restates the code and has to be kept in step with it.
