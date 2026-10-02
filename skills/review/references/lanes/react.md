# React lane

Does the React code follow the Rules of React, keep state derived and owned in one place, and avoid the known performance traps?

## Correctness rules

From react.dev ([Rules of React](https://react.dev/reference/rules), [You Might Not Need an Effect](https://react.dev/learn/you-might-not-need-an-effect)):

- Components and hooks are pure: idempotent, side effects outside render, props, state, and hook arguments never mutated, values never mutated after being passed to JSX.
- Hooks only at the top level and only from React functions. Components are never called directly, and hooks are never passed around as values.
- Effects only synchronize with external systems, for code that runs because the component was displayed. Flag an effect that:
  - updates state from props or other state (compute it during render instead);
  - resets state when a prop changes (use a `key`);
  - runs logic caused by a user interaction (move it to the event handler);
  - chains state updates through several effects (compute the next state in the handler);
  - notifies a parent of a state change (call both in the same handler, or lift the state);
  - subscribes to an external store by hand (use `useSyncExternalStore`).
- An effect that fetches data has cleanup that ignores stale responses. Prefer the project's data layer over raw effect fetching.
- State has one owner. Flag duplicated state that can drift, and state that stores what could be derived.
- List keys are stable identities, not indexes, for lists that reorder.

## Performance and composition

Two Vercel skills hold the detailed rules. Read each `SKILL.md` index, then open only the rule files for categories the diff touches:

- `~/.agents/skills/vercel-react-best-practices/` covers waterfalls (`async-`), bundle size (`bundle-`), server rendering (`server-`), client fetching (`client-`), re-renders (`rerender-`), rendering (`rendering-`), JavaScript hot paths (`js-`), and advanced patterns such as stable callback refs and effect events (`advanced-`).
- `~/.agents/skills/vercel-composition-patterns/` covers boolean-prop proliferation, compound components, state lifting, explicit variants, and React 19 API changes.

Check `package.json` for the React version, the framework, and React Compiler, then adjust the rules to the project:

- Rules naming Next.js APIs (`next/dynamic`, `after()`, server components, server actions) apply only when the repo uses Next.js.
- `client-swr-dedup` assumes SWR. Use the project's data layer instead; in a Convex app, Convex queries already deduplicate and subscribe.
- When the repo enables React Compiler, skip manual `memo`, `useMemo`, and `useCallback` findings unless a measurement shows the compiler missed the case.
- A rule that names an API (`<Activity>`, `useEffectEvent`, `use`, the React 19 `ref` prop) applies only on the React version that ships it.
- The rule files' impact labels (CRITICAL, HIGH) rank typical impact across apps, not severity in this diff. Report the impact you can show here.
