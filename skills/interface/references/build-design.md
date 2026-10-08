# Build from a design

Turn a Figma file or a design image into code that matches it. Read the design at its source, build with what the project already has, then compare the result against the design before calling it done.

The design decides. Values come from the design file, never from taste or a pattern liked elsewhere. A change the design does not show is a deviation, and a deviation is the user's call. Where the design breaks a rule in [baseline.md](baseline.md) or [color.md](color.md), build it as designed and report the conflict with the rule it breaks.

## 1. Read the design at its source

A Figma link means the Figma MCP. Search the available and deferred tools for `figma` before saying it is unavailable; the server often sits under a name you did not expect. A server that lists only an authenticate tool is connected but signed out, so ask the user to authenticate. With no Figma tool at all, ask the user to connect one, and do not build from memory meanwhile.

| Tool | Gives you | Use it for |
| --- | --- | --- |
| `get_design_context` | Reference code, exact values, bound variables, component instances, asset downloads, optionally a screenshot | Every frame in scope, one call each, with the screenshot requested in the same call |
| `get_screenshot` | A render of the node | The comparison target when the design context returned none |
| `get_variable_defs` | The variables the node uses, with names and values | Mapping design variables onto project tokens |
| `get_metadata` | The layer tree with ids and sizes, no styling | Large pages, to find which child nodes to read |

A Figma URL carries the file key after `/design/` or `/file/` and the node in `node-id`; the URL writes the node as `1-2`, the tools take `1:2`. A link with no `node-id` points at no frame in particular, so list the frames with `get_metadata` and confirm which ones ship. A design context flagged as sparse is a summary, not values: read the visible children it names and build from those. The reference code it returns (React with Tailwind and raw values by default) is a reference; translate it through the mapping below and never paste it.

Trust variable names over raw values, Code Connect mappings over name matching, auto-layout gap and padding over absolute positions, and downloaded assets over Figma URLs, which expire. The screenshot is the comparison target, never an asset in the build.

A screenshot or exported image has no values to read. Sizes are ratios to the capture, so state the scale you assumed and treat every measurement as an estimate. Ask for the Figma link when one exists, since it replaces the whole estimate.

Scope the run to the frames named. Frames that show the same thing at different widths are one piece at several breakpoints, not separate pieces. This step is done when you hold a screenshot of every frame in scope and its values for spacing, size, radius, color, type, and the components used.

## 2. Map the design onto the project

Read the project's tokens and component library before writing anything. Then map every design value to what exists:

| In the design | In code |
| --- | --- |
| A bound variable or style | The token with the same name or the same value |
| A raw value that equals a token | That token |
| A raw value with no token | The nearest existing token, listed in the report as rounded |
| A component instance | The project's component of that name, with the variant the design shows |
| A component instance with no project equivalent | Plain markup in place, listed as a deviation, and ask whether a component should exist |
| A one-off group of layers | Plain markup in place, not a new component |

Never add a token, a component variant, or an arbitrary value to hit a number. Stop and ask which way to go when rounding would visibly change the design: more than 2px on spacing or size, or a color landing on a different step.

Check what data the design needs and wire it to what exists. Where the backend for part of it does not exist yet, build that part as UI fed by props and name it in the report as unwired.

## 3. Build only what the design shows

Implement the frames, the breakpoints the frames define, and the states the file draws, such as hover, empty, or error. A state the file does not draw is not yours to design: leave it to the existing component's default and list it as missing.

Leave everything around the piece as it was. No neighbouring copy edits, no icon swaps, no cleanups in passing. A diff wider than the design is the most common way this goes wrong.

## 4. Compare against the design

Render the build at each frame's width beside the design screenshot and walk it element by element, comparing the properties step 1 collected. "Gap is 12px, design is 16px" is a finding. "Feels a bit tight" is not.

With a browser at hand, screenshot each width and compare. Without one, hand over the local URL with the widths to check and say the comparison is unverified. Do not report a match you did not look at.

Fix every mismatch you caused, then compare again. This step is done when every remaining difference is a rounding or a question.

## 5. Report and stop

| Element | Design | Built | Status |
| --- | --- | --- | --- |
| Card padding | 20px | `p-5` | Matches |
| Title size | 15px | `text-sm`, 14px | Rounded to token |
| Badge | Filled pill | Text label | Deviates, asked: no badge component exists |

Then list, one line each, omitting a list with nothing in it:

- **Unwired.** What renders from props until the backend exists.
- **Missing states.** What the design does not draw.
- **Rule conflicts.** Where the design breaks a baseline or color rule, with the rule.

Close by saying where the build is running and at which widths you compared.

## Before you finish

| You notice | Fix |
| --- | --- |
| "Figma isn't connected" written before any tool search | Search the tools for `figma` first |
| Values in code that appear in no Figma response, only in the screenshot | Read them from the design context |
| An arbitrary utility such as `w-[343px]` or a raw hex in the diff | Map it to a token, or ask if rounding shows |
| A new file under the components directory for a frame that is not a component | Inline it as plain markup |
| A loading or error branch the design never drew | Remove it, keep the default, and list it as missing |
| Files in the diff that no frame touches | Revert them |
| A contrast or focus change the design does not show | Restore the design and report the conflict |
| A comparison claimed with no screenshot of the build | Render each frame width, or say it is unverified |
| Hard-coded sample data with no mention in the report | List it under **Unwired** |
