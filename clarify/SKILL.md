---
name: clarify
description: Audit and rewrite unclear product, interface, and UX copy so users understand what happened and what to do next. Use when improving UI text, error messages, form labels, buttons, CTAs, empty states, success messages, loading states, confirmation dialogs, navigation labels, accessibility copy, or translation-ready strings.
---

# Clarify

Use this skill to find unclear, confusing, or poorly written interface text and rewrite it. Vague copy creates support tickets and abandonment; specific copy gets users through the task.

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

Good UX writing is usually invisible. Users should understand immediately without noticing the words.

## Rewrite Rules

- Be specific: `Enter email` becomes `Enter your email address`.
- Be concise: cut filler, but keep enough context to act.
- Use active voice: `Save changes`, not `Changes will be saved`.
- Tell users what to do next, not only what happened.
- Keep terminology consistent. Do not vary words for variety.
- Include examples when format expectations are easy to miss.
- Do not blame users.
- Do not use humor for errors.
- Do not use placeholders as the only labels.
- Do not use vague buttons like `OK`, `Submit`, `Yes`, or `No` when a specific action fits.

## Common Rewrites

- Error: explain what happened, why if useful, and how to fix it.
- Form label: name the field clearly; put format examples in hint or placeholder text.
- Button or CTA: use a specific verb + object, such as `Create account` or `Save changes`.
- Tooltip/help: answer the implicit question without repeating the label.
- Empty state: explain why it is empty and offer the next action.
- Success: confirm what happened and what happens next.
- Loading: say what is happening and set expectations for long waits.
- Confirmation: name the exact risky action, consequence, and specific confirm/cancel labels.
- Navigation: use user-facing domain language, not internal jargon.

For detailed patterns and examples, see [REFERENCE.md](REFERENCE.md).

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

When copy is clear, hand off visual fit, spacing, truncation, and interaction polish to `interface-quality` or `make-interfaces-feel-better` if the UI also needs a final product-quality pass.
