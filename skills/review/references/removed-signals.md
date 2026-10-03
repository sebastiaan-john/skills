# Removed signals

What to look for on the `-` side of a hunk. A row here is a lead, not a finding. A removal is a regression only when nothing in the change replaces it, so check the replacements list before reporting, and say which lane's rules confirm the loss.

| Removed from the `-` side | Lane | What to check |
|---|---|---|
| A guard, early return, null check, or bounds check | `correctness` | The path it protected is now reachable with the bad input |
| A `try`/`catch`, error branch, or cleanup (`finally`, unsubscribe, abort, `clearTimeout`) | `correctness` | The sad path leaves usable state and nothing leaks |
| A test, assertion, or test case | `tests` | The behavior it proved is still covered somewhere |
| An authorization or authentication check | `security` | The neighbors still perform it and the record-level check survived |
| Input validation or escaping before a sink | `security` | The input path to the sink is still safe |
| A type narrowing, exhaustiveness check, or schema field | `typescript` | The union or shape is still handled completely |
| An exported symbol, route, prop, env var, or serialized field | `blast-radius` | No consumer inside or outside the repo still reads it |
| `aria-label`, `aria-labelledby`, `aria-describedby`, `aria-live`, `role=` | `ui` | The control or region kept its accessible name or announcement |
| `alt=`, `<label`, `for=`, `scope=` | `ui` | Image, field, or table cell kept its programmatic association |
| `<button>`, `<a>`, `<nav>`, `<main>`, `<ul>` replaced by `div` or `span` | `ui` | Keyboard and assistive behavior were not traded for styling |
| `:focus-visible`, `outline`, `tabindex` | `ui` | Keyboard users kept a focus indicator and the element stayed in the tab order |
| `prefers-reduced-motion`, `(hover: hover)` | `ui` | Motion and hover still respect the user's device and preference |
| `text-wrap`, `line-clamp`, `overflow-wrap`, `tabular-nums` | `ui` | Wrapping, truncation, or numeral alignment did not silently change |
| A color token swapped for a literal, or for a lighter token | `ui` | The rendered contrast pair still passes |
| A user-facing string deleted or shortened | `ui` | The label, error, or empty state kept the information it carried |
| A comment stating a constraint | `slop-comments` | The constraint is now enforced elsewhere or shown false |

## Equivalent replacements

These clear the signal. Check for them before reporting, or refactors come back as regressions:

- A guard moved to the boundary, a type, or a lint rule that makes the bad input impossible.
- A test deleted with the behavior it tested, or replaced by one at the interface the change deepened.
- An authorization check moved into a shared middleware or wrapper the new code runs through.
- `aria-label` giving way to `aria-labelledby` pointing at visible text.
- An explicit `role` dropped because the element became the native equivalent.
- `outline` replaced by a `box-shadow` focus ring that is still visible against every adjacent color.
- `tabindex="0"` dropped from an element that is now natively focusable.
- A color literal replaced by a token that renders the same pair.
- A string moved into the translation catalog rather than deleted.

## Searching the removed side

Restrict the search to deleted lines so additions do not mask a removal, then read the surrounding hunk before deciding. A removed attribute means nothing without the element it came from, and `-U0` hides that context on purpose.

```bash
git diff -U0 <base>...<head> | grep -E '^-[^-]' | grep -E 'aria-|role=|alt=|focus|tabindex|prefers-|catch|return|throw|assert|expect\('
```
