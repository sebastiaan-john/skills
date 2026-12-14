### Prototype

Use a throwaway prototype to settle a design or behavior question before committing to an implementation.

1. Scope the decision the prototype exists to make: which layout, which interaction, which density, or for an empirical fork which behavior, timing, or approach. No decision means no prototype; route to Feature.
2. When the design space is open, gather prior art and summarize it as a moodboard of themes, palettes, and layouts and let the user pick directions before building.
3. Build throwaway in an isolated scratch dir, separate from production source. For a visual decision, vanilla HTML/CSS/JS or the lightest stack that renders the idea, CDN deps, a dev server with hot reload. For a behavioral or timing decision, the smallest script that exercises the question. No production framework, no tests, no abstractions.
4. When comparing alternatives, build them behind one switcher (buttons or a keypress), each variant labeled so the user can name it.
5. Verify on the matching surface. For a visual decision, screenshot each variant via the project's verification skill and drive the interaction; the eye is the test. For a behavioral or timing decision, observe the thing you are deciding by logging the timing, printing the output, or watching the render.
6. Present alternatives, evidence, and a recommendation through an available file preview or local server. For a visual decision, wait for the user's pick before editing real components. Continue the chosen direction through **Feature** only when implementation is authorized.
