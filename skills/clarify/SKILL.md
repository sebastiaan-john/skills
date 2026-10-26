---
name: clarify
description: Audit or rewrite unclear product copy, labels, errors, and instructions for their intended users.
---

# Clarify

Find unclear interface text and rewrite it so users get through the task. Leave machine contracts (API payloads, enum values, config keys, logs, parseable output) and user-generated content exactly as they are.

## Required Context

Before rewriting, identify or ask for:

- Audience technical level: technical, semi-technical, general, first-time, expert, admin, customer, internal operator.
- User mental state: confident, confused, rushed, stressed by an error, making a risky choice, celebrating success.
- Product context: where the string appears and what the user is trying to do.
- Constraints: character limits, localization needs, brand voice, accessibility requirements.

If the user has not provided this context, infer it from surrounding UI and call out the assumption briefly.

## Assess Current Copy

Look for:

- Jargon users may not know.
- Ambiguity or multiple possible meanings.
- Passive voice that hides the actor or next step.
- Copy that is too wordy, too terse, or redundant.
- Assumptions about knowledge the user may not have.
- Missing context about what happened, why it matters, or what to do next.
- Tone mismatch for the user's emotional state.
- Inconsistent terminology across the flow.

## Plan Improvements

For each copy area, decide:

- Primary message: the one thing users need to know.
- Action needed: the next step, if any.
- Tone: helpful, serious, reassuring, celebratory, apologetic, or neutral.
- Constraints: length, layout, translation expansion, and screen-reader context.

## Rewrite Rules

- Be specific: `Enter email` becomes `Enter your email address`.
- Be concise: cut filler, but keep enough context to act.
- Tell users what to do next, not only what happened.
- Describe the problem, not the user's mistake: `This field is required`, not `You made an error`. No humor in errors: users are already blocked.
- Give every field a persistent label. Placeholders disappear when users type.

## Common Rewrites

- Error: explain what happened, why if useful, and how to fix it.
- Form label: name the field clearly; put a format example in hint or placeholder text when the format is easy to miss.
- Button or CTA: use a specific verb + object, such as `Create account` or `Save changes`, instead of `OK`, `Submit`, `Yes`, or `No`.
- Tooltip/help: answer the implicit question without repeating the label.
- Empty state: explain why it is empty and offer the next action.
- Success: confirm what happened and what happens next.
- Loading: say what is happening and set expectations for long waits.
- Confirmation: name the exact risky action, consequence, and specific confirm/cancel labels.
- Navigation: use user-facing domain language, not internal jargon.

For weak/better examples, templates, and rules per string type, plus capitalization, settings, voice, accessibility, and translation, read [REFERENCE.md](REFERENCE.md).

## Verification

Check every rewrite for:

- Comprehension: can users understand without extra context?
- Actionability: do users know what to do next?
- Brevity: is it as short as possible while still clear?
- Consistency: does terminology match the rest of the product?
- Tone: does it fit the user's moment?
- Accessibility: do links, alt text, labels, and icon labels work without visual context?
- Translation: are strings complete, contextual, and flexible enough to expand?

## Handoff

When copy is clear, hand off visual fit, spacing, truncation, and interaction polish to `interface` if the UI also needs a final product-quality pass.
