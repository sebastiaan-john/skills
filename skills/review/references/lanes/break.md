# Break lane

Does each new or changed component survive worst-case content? A component built against one happy path looks finished until real content arrives. This lane imports the real component from the project and renders it in every scenario that can reach it. The scenarios sit on one throwaway page in the isolated checkout the lead gave you, and the report says what visibly broke.

The lane observes; it does not judge craft. A finding is something that broke on the page, in concrete terms ("text escapes the field's right edge", never "spacing feels tight"). Craft and accessibility judgments belong to the `ui` lane. A predicted failure is not a finding; render it or leave it out.

## Steps

1. **Pick the components.** From the changed paths, take each component the change adds, and each changed component that renders text, lists, or data it does not author. Skip components whose content the codebase fully controls. Name the ones you skipped.
2. **Infer the scenarios from the component.** Read its props, slots, states, and the data it renders. Walk the axes below and keep only those whose cue matches. Write the kept scenarios down, one line each, and say which axes you dropped and why.
3. **Build one harness page.** A scratch route inside the app, client-side where the framework splits server and client components so fixture props do not vanish at the boundary. Import the real component. Render it once per scenario in a single column with a short label above each instance. Widths are fixed-width containers on the page beside the full-width one, so one load shows every width. Labels, container widths, and fixture props are everything the page adds. No fonts, styles, theme simulation, or token swaps of its own: a component observed under any of those is a different component. The harness never imports production state or wires to live data.
4. **Look once.** Load the page, read every scenario top to bottom, and note what visibly broke. Capture one screenshot of the page, or one per section when it does not fit, as evidence for the lead.
5. **Report.** A table, broken scenarios first, with the scenario, what was observed, and the axis. "Everything survived" with the scenario list is a complete report. Say where the page is and leave it in the isolated checkout; the lead decides when it goes.

## Scenario axes

Each axis carries a cue. Cue matches, axis stays; cue fails, axis is dropped and the drop is named.

**Content length.** Cue: the component renders text it does not author (user input, CMS content, API data, translations).

| Scenario | What it catches |
|---|---|
| Empty string | Collapsed boxes, floating labels with nothing to float over, placeholder-only inputs |
| One word | Buttons and badges sized to their longest expected content |
| Typical content | The baseline the others are judged against |
| Several sentences | Wrapping, line-height at multiple lines, containers that assumed one line |
| One unbreakable string | A long URL or `Donaudampfschiffahrtsgesellschaft`: overflow with no wrap opportunity |

**Content shape.** Cue: the text can come from users or locales the team does not write in.

| Scenario | What it catches |
|---|---|
| Emoji, alone and mixed into text | Line-height jumps, broken vertical centering, truncation splitting a character |
| RTL and mixed-direction text | Direction handling, punctuation on the wrong side, an LTR name inside an RTL sentence |
| Diacritics and tall scripts | Clipped ascenders and descenders in tight line boxes |
| Numbers where columns align | Proportional figures wobbling in tables and timers |

**Quantity.** Cue: the component repeats over items (lists, tables, grids, tag rows, avatar stacks).

| Scenario | What it catches |
|---|---|
| Zero items | Blank regions, missing empty states |
| One item | Grids and layouts designed around plural content |
| The realistic count | The baseline |
| Ten times the realistic count | Missing scroll or pagination, performance collapse, sticky elements unsticking |

**Container.** Cue: always. The component does not choose its container's width.

| Scenario | What it catches |
|---|---|
| A 320px container | Clipping, horizontal scroll, controls escaping the box |
| Squeezed by a flex or grid sibling | Min-content blowout, the component refusing to shrink |
| A very wide container | Unbounded measure, stretched controls, content pinned to opposite edges |

**State.** Cue: the component has the state as a prop. Render only states that arrive as props; focus and hover are for the lead to try on the page.

| Scenario | What it catches |
|---|---|
| Loading | Layout shift when content arrives, spinners with no accessible name |
| Error | Messages that overflow, color as the only signal |
| Disabled | Contrast collapse, focus behavior on disabled controls |

**Environment.** Cue: the project supports the mode. Dark mode, browser zoom, and reduced motion are viewing modes, not page content; the page renders nothing for them. Toggle them in the browser while viewing and name them in the report. Simulating one on the page, such as re-declaring dark tokens under a class, observes a different component.

## Before you finish

| Mistake | Fix |
|---|---|
| Every axis run against every component | Keep only the axes whose cue matches, and say which you dropped |
| A predicted failure reported as observed | Render it, or leave it out |
| A scenario rendered empty | The harness is broken, not the component; make the page client code and re-check |
| A rebuilt lookalike in the harness | Import the real component from the project |
| The harness restyles or re-themes the component | Labels and widths are all the page adds |
| The viewport resized scenario by scenario | Widths are fixed containers on the page; one load shows them all |
| Findings phrased as taste | Report what was visible, or nothing |
| A clean run padded with suggestions | "Everything survived" plus the scenario list is the report |
