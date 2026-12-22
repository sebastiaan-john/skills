# Landing pages

For marketing pages, tool pages and model pages. In an existing product, the shipped home page sets the look: start from its components, type, colors and section shapes. A new visual direction needs an explicit request. With that request, or when no shipped look exists, set the direction with `new-direction.md` first.

## Start from the search

- Write down what a visitor searching the page's keyword wants to know. Check the current results page and the top pages' FAQs.
- Answer the main question in the hero or the first section. Every later section answers another searched question.
- Lead with what the product makes. Real output, large, beats a description of it.

## Hero

- One heading, one line of support, one button. Name the result on the button ("Age my photo"), and let the press open the picker or the tool.
- Leave out upload boxes and prompt boxes. Exception: a tool that starts from a typed prompt may use the product's shared prompt component when the hero has room.
- At most one short price line by the button. No format lists, counts, privacy lines or fine print.
- Heading, support and button fit the first screen on desktop and phone. For a full-height hero use `min-h-dvh`, not `h-screen`.

## Sections

- Carry sections with media and type. A tab row is fine; a fake app panel or a mini version of the tool is not.
- Vary the layout between neighboring sections. Repeated image-left, text-right rows read as a template.
- Close with one strong visual, one button and one price line.

## Copy

- Say what the visitor gets. Never list what the product lacks ("No free trial") or open an FAQ answer with "No". "Is it free?" gets the price and what it buys.
- Keep credits and unit costs to the pricing section and one cost question. Quote the cheapest option without a caveat about settings.
- No captions saying that people, brands or images are invented, AI-generated or placeholders.
- No failure rates, outage history or notes about broken runs. State a real limit, such as a maximum length, as a limit.
- Leave out the vendor that serves a request and the model behind a feature. A model page names its model, and its examples come from that model.

## Checks

- Capture the full page at desktop and phone widths after the reveal animations finish. A direct child of an animated hero that toggles `display` at a breakpoint can replay its fade and leave a blank gap in the capture, so wrap it.
- The hero image or video poster loads first and has a fixed size, so nothing shifts.
- Reduced motion shows every section without scrolling effects.
- A review score is input. The owner's judgment of the page decides.
