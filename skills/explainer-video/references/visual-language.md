# Visual language

## Objects and pictures for software problems

Explain with the concrete object first: it moves, and the viewer already knows what it does. Bring in the abstract picture afterwards, and say what its marks mean. Time runs left to right on every timeline.

| Problem shape | Concrete object | Abstract picture, later | Motion that carries the point |
|---|---|---|---|
| Lock, lease, mutex | A key handed between requests; whoever holds it may write | Timeline of who holds the key, bars colored by holder | The key flies to a request and back; a request without it waits on a clock, then fails |
| Shared state, ledger, counter | An account book with a balance | The same book, rows changing | Two copies of the balance fly out, change, and overwrite each other: the lost update |
| Race, ordering | Two clerks editing one page | Lanes on a shared time axis | One playhead crosses every lane; the bad interleaving lines up vertically |
| Queue, rate limit, backpressure | A line at a counter | Queue length over time | People join faster than the counter serves; the line grows off screen |
| Cache, staleness | A note copied from the source | Source and copy side by side | The source changes; the copy keeps the old value until it refreshes |
| Request flow, call chain | A letter passed between desks | Row of `node` boxes with arrows | A dot travels the arrows; the slow hop holds it |
| State machine, lifecycle | A token moving between labeled stops | Nodes in a ring with event-labeled arrows | The token moves; the missing edge draws red, then the fixed edge green |
| Polling, retry, backoff | Someone asking "done yet?" | Ticks on a timeline | Questions land at their real spacing; the spacing or cost changes with the fix |
| Diff of a few lines | The lines themselves | Old and new stacked | `TransformMatchingShapes` from the old line to the new one |

## The 3Blue1Brown look

- **Ground.** Black background (Manim's default), Computer Modern type (the helper's `label` and `code`), and Manim's built-in colors, which are 3Blue1Brown's palette: `BLUE`, `TEAL`, `GREEN`, `YELLOW`, `GOLD`, `RED`, `PURPLE`, `GREY_B` for secondary text, `GREY_D` for axes. Give each actor one color for the whole video. `RED` means failure, `GREEN` the fixed path, and `YELLOW` the one thing that matters right now.
- **Text writes itself in.** Bring labels on with `Write`; shapes with `Create` or `DrawBorderThenFill`. Take things off with `FadeOut`, usually with a small `shift`.
- **Continuous motion.** Drive the main picture from a `ValueTracker` and draw it with `always_redraw`, so it changes as a smooth function of one parameter (time, load, size) instead of in jumps. Sweep the tracker with `rate_func=linear` when it stands for elapsed time.

  ```python
  t = ValueTracker(-6.4)
  live = always_redraw(lambda: VGroup(*[span(h, until=t.get_value()) for h in holds], playhead(t.get_value())))
  self.add(live)
  self.play(t.animate.set_value(0), run_time=4, rate_func=linear)
  live.clear_updaters(); self.remove(live); self.add(*holds)  # freeze before transforming pieces
  ```

- **Change the picture, never swap it.** Show the fix by transforming the existing objects (`Transform`, `ReplacementTransform`, `TransformMatchingShapes`) so the eye follows each piece from old to new.
- **Focus.** Dim context to about 0.3 opacity rather than removing it. Group with a `Brace` and a label. Name a single element with `Circumscribe`, `Indicate`, or `Flash` as the voice says it.
- **Camera.** Zoom into the detail that carries the insight with `self.camera.frame.animate.scale(0.7).move_to(point)`, then back out with `scale(1 / 0.7)`. Frame the zoom so no box is cut in half.
- **Land on the word.** Put `self.cue("word")` before each motion that the narration names, so it starts as the word is spoken.
- **Text is short.** On-screen text is a label of a few words or an exact identifier. A full sentence appears only to quote a real error message.
- Establish the rule before showing it broken. One dominant motion at a time. Most `run_time` values sit between 0.6 and 1.6 seconds. Flat fills and strokes only, with no glow, gradients, or 3D tilt.

## Layout

- The frame is 14.2 by 8 units with the origin at the center. Keep content within x of plus or minus 6.5 and y of plus or minus 3.6.
- Put actors along the top (y about 2.8), the main picture through the middle, and labels for the fix and the cost below it. The last frame is the densest; plan its positions first.
- Label sizes 32 to 40 and code sizes 28 to 34. Computer Modern is thin, so it needs the size.
- Place labels with `next_to(..., buff=0.2)` and `align_to`, then check the contact sheet. Dots and arrows that drop onto the device from above cross anything placed between the actors and the device.

## Manim pitfalls

- `Transform(a, b)` keeps `a` on screen looking like `b`; later animations must target `a`. `ReplacementTransform(a, b)` swaps in `b`.
- An `always_redraw` group cannot be transformed piece by piece. Freeze it into static objects first, as in the snippet above.
- `LaggedStart(*anims, lag_ratio=0.3)` staggers related items. A stagger above about 0.5 reads as separate actions.
- `GrowFromEdge(rect, LEFT)` grows from the left edge, which reads as "starts now and lasts".
- `Text` uses Pango with system fonts. The helper falls back to Georgia and Menlo when Computer Modern is missing and prints how to install it.
