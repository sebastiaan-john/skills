# Audit Workflow

Use this reference when the user asks for a review, audit, critique, or "what feels off".

## Read Before Judging

1. Read the target file and nearby components.
2. Check project conventions: design tokens, components, animation library, accessibility helpers, metadata system.
3. Infer the product context. Do not apply playful-site rules to productivity software, or productivity austerity to a creative page.
4. Check all expected states: loading, empty, success, error, disabled, focus, hover, active, mobile, and reduced motion.

## Review Order

1. Accessibility and keyboard behavior.
2. Broken layout, overlap, text fit, and responsive behavior.
3. Interaction states and user feedback.
4. Motion purpose, timing, performance, and reduced motion.
5. Visual polish: hierarchy, spacing, radii, shadows, typography, hit areas.
6. Metadata for public/shareable pages.

## Finding Format

Lead with findings. Keep each finding actionable.

```markdown
**Findings**
- P1 Missing accessible name - `src/Button.tsx:42`
  Icon-only buttons are silent to screen readers. Add `aria-label` and mark the SVG `aria-hidden`.
```

## Severity

- P0: broken critical path, severe accessibility blocker, privacy/security metadata mistake.
- P1: keyboard/focus failure, form error failure, severe responsive overlap, janky core interaction.
- P2: confusing hierarchy, missing state, excessive or missing motion, metadata/social issue.
- P3: polish detail, consistency drift, minor typography or visual refinement.

## Fixing Guidance

- Prefer minimal diffs.
- Preserve existing abstractions unless they are the cause of the issue.
- Do not migrate UI libraries without explicit approval.
- Verify with the browser or screenshots when visual behavior matters.
- Run available checks after code changes.

## Polish Change Format

When the task is polish-oriented rather than a bug review, present concrete before/after changes as a markdown table. Group rows by principle and keep each row focused on one detail.

```markdown
#### Concentric radius

| Before | After |
| --- | --- |
| `rounded-xl` on parent and child | `rounded-2xl` parent, `rounded-lg` child with `p-2` |

#### Transition specificity

| Before | After |
| --- | --- |
| `transition-all duration-300` | `transition-[opacity,transform] duration-180` |
```

Do not output empty tables for principles that did not apply.
