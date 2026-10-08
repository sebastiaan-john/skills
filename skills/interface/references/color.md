# Color

A color system is a small set of ramps, named by role and verified against the backgrounds they render on. Most color bugs are system bugs: a value picked in isolation, a token borrowed because it looked right, a pair nobody measured. Color has exact answers, so never report a contrast value you did not measure and never estimate a color you could compute.

## Match the project's system

Reuse the project's tokens and notation. A consistent hex system beats hex with `oklch()` scattered through it; a second notation added to fix one value makes the palette harder to reason about. For a new system, `oklch()` is the best default because its lightness and chroma behave the way the ramp rules below describe.

## A system is ramps, not colors

One neutral ramp, one accent ramp, and only the status ramps the product renders (`danger`, `warning`, `success`, `info`). A `warning` ramp nothing imports is maintenance for zero pixels. A second accent hue earns its place only when two things must be distinguishable at a glance, and it never sits adjacent to the first.

Neutrals carry 80 to 90 percent of the interface and need the most steps. A pure gray ramp is a good default; tinting it a few percent toward the accent is a stylistic option, not a correction, and whichever you pick holds across the whole ramp. Status hues stay distinct from the accent: a red brand cannot have a red danger ramp, or destructive and primary are the same button.

## Every step has a job

A ramp is not a gradient to pick from by eye. Generate the steps the roles below call for and skip the rest.

| Role | Tailwind | Radix |
| --- | --- | --- |
| Page background | `50` | `1` |
| Subtle background | `50` | `2` |
| Component background | `100` | `3` |
| Component hover | `200` | `4` |
| Component active or selected | `200` | `5` |
| Subtle border | `200` | `6` |
| Border, separator | `300` | `7` |
| Strong border, focus ring | `400` | `8` |
| Solid fill | `500` | `9` |
| Solid fill hover | `600` | `10` |
| Low-contrast text | `700` | `11` |
| High-contrast text | `900` | `12` |

Radix defines steps by role, so step 9 is the solid fill in every ramp and appearance and the dark scale is a separate ramp reusing the numbers. Tailwind defines steps by lightness, so the mapping inverts in dark mode and the role mapping belongs in the semantic tier. Match whichever the project uses.

A well-formed ramp steps evenly in perceived lightness, holds one hue end to end, peaks in vividness mid-ramp, and sits denser at the light end. Both ends stop short of pure black and white. Use a color library rather than eyeballing it.

## Two tiers of token

Primitives name a value (`--blue-500`, `--neutral-200`) and are never applied in a component. Semantic tokens name a job (`--color-text-secondary`, `--color-border-subtle`), point at a primitive, and are the only tier components reference. That seam is what makes theming possible: dark mode, a white-label theme, and an increased-contrast variant all repoint the semantic tier and leave components untouched.

Naming grammar is `--color-{role}-{variant}-{state}` with one word per concept: `text` not `fg` or `ink`, `bg` not `background`, `border` not `stroke`, `accent` for the brand. Reserve `primary` for "most prominent of its group", never for the brand, or `--color-text-primary` beside `--color-primary` makes every `primary` ambiguous.

A system is complete when every role has a token. The roles are surfaces (page, surface, raised, sunken, scrim), text (primary, secondary, disabled, inverse, on-accent), borders (subtle, default, strong, focus ring, separator), and accent (subtle background, border, solid, solid hover, text). Each shipped status adds a subtle background, border, solid, and text. Separator and border are separate roles even when they share a value today. A component-level tier (`--color-button-danger-bg`) is a documented exception; twenty of them mean the semantic tier is missing roles.

Use a token only in its role. A separator token used as text color works until borders get lighter and the text goes with them. If a role has no token, add the token.

## One color, one meaning

Use a hue for one purpose across the whole interface, treating anything within 15 degrees of hue as the same color. If the accent means interactive, that hue on static text tells users to click something that is not clickable. Color is never the only carrier of meaning; pair status color with an icon or text.

Fill exactly one action per view. Put the color on the background, not the label: a filled button reads as primary across the room, accent-colored text on a neutral button reads as a link. Several colored backgrounds are fine when they encode distinct states or categories.

## Measure the rendered pair

Measure a foreground against the background it renders on, meaning the nearest ancestor that paints one, not the page background. Include opacity and any image beneath it, in both light and dark mode.

| Content | WCAG 2 AA | APCA minimum |
| --- | --- | --- |
| Body text, under 24px | 4.5:1 | Lc 75 |
| Large text, 24px or 18.67px bold and up | 3:1 | Lc 45 to 60 |
| Labels and headlines | 4.5:1 | Lc 60 |
| UI components, icons, focus rings | 3:1 | Lc 30 |

`text-white` on a Tailwind `500` fill fails 4.5:1 for most hues, so measure it and move the fill to `600`. Text over a color with alpha (`/50`, `rgba(`, `color-mix()` with `transparent`) has no pair to compute from the tokens; measure the rendered result or use a solid token.

WCAG 2 has the legal standing; APCA models perception better and is the tiebreaker above it. When a pair fails, report the pair, the measured value, and the threshold it misses. Changing the colors is a design decision; do it when asked, by moving lightness and holding hue, then remeasure. A mid-lightness background caps what any text color can reach, so it is the background that has to change.

## Gradients

The interpolation space is a look, not a correctness setting. `in oklab` is the best default: even brightness, no hue surprises. `in oklch` travels around the hue wheel and stays vivid, so reach for it when a two-hue gradient goes gray in the middle. The sRGB default darkens and mutes the midpoint.

## Dark mode

Reverse the light palette as a starting point, then reduce vividness, widen the dark end so near-black surfaces stay distinguishable, and recheck every pair. Pick one switching mechanism (`prefers-color-scheme` or a class) and use it throughout. Declare the sRGB value first and override P3 colors inside `@media (color-gamut: p3)`.

## Auditing an existing palette

Collect every literal (hex, `rgb(`, `hsl(`, `oklch(`, utility prefixes, SVG `fill` and `stroke`, chart configs, email templates). Sort by perceived lightness within each hue family so near-duplicates surface as neighbors. Collapse colors closer than about one ramp step, keeping the one used most and never averaging. Assign each survivor a role from the table above; a color matching no role is a missing token or a mistake. Report the inventory before changing anything, since consolidation changes rendered output on screens nobody asked you to touch.
