---
name: unlecture
description: Audit copy, UI eyebrows, prompts, skills, and consent friction for lectures, defensive framing, hedges, invented restrictions, and decorative chrome; rewrite to state what the product does.
---

# Unlecture

The reader is an adult using a creative tool. State what the product does, what it costs, and where its real limits sit. Cut anything that scolds the customer, treats them as a suspect, invents rules the product does not enforce, or pads headings with decorative chrome.

Three targets share one root habit (defensive or template-driven padding):

- A **lecture** tells the user how to behave, adds unbacked restrictions, or injects legal or AI-disclosure caveats into pitch copy, prompts, or agent replies.
- An **eyebrow** is a small uppercase kicker, overline, or pill badge above a heading that restates the heading or labels an obvious section (`HOW IT WORKS`, `FEATURES`, `FREE TOOL`).
- **Performative friction** is a checkbox, modal, or pre-flight question that shifts liability without enforcing a real product requirement.

## Scope

Audit every surface where these appear:

- **Customer-facing copy and UI:** heroes, feature and model pages, pricing, FAQs, tutorials, free tools, programmatic SEO pages, onboarding, empty states, emails, store listings, metadata, and section kickers or badges. For generated pages, audit the template and its data files rather than every rendered URL.
- **Internal prompts and shipped skills:** prompt templates, system prompts, model playbooks, agent skills, MCP tool descriptions, and content validators or blocklists.
- **Consent controls:** checkboxes, confirmation modals, and pre-flight gates in UI flows and tools.

Terms of service, privacy policies, cookie banners, and other legal pages keep their text. Flag legal text only when it sits inside a pitch or flow; replace it with a footer link.

## Steps

1. **Inventory.** List every source in scope: page components, templates, SEO data files, MDX or CMS content, i18n files, emails, store listings, metadata, prompt templates, shipped skills, and validators. Seed with the grep below, then read each template, data file, and prompt in full, because most lectures and eyebrows carry no keyword.

   ```bash
   rg -i "responsib|mislead|deceiv|consent|permission|copyright|ownership|you have the rights|you may use|belongs to|public figure|celebrit|original character|other people's brand|trademark|honest|guarantee|results vary|legal|before (you )?(us|publish|shar|post|rely)|always (check|review)|inspect|ethic|misuse|abuse|fraud|disclaim|ai[- ]generated|ai label|synthetic media|tracking-widest|eyebrow"
   ```

   Done when every in-scope source is listed and every template, data file, and prompt file has been read in full.

2. **Classify.** Tag each finding with every matching category from the table below. Group patterns repeated across pages into one row listing all locations. Done when every spotted instance has a category and file location.

3. **Check enforcement and intent.** For every restriction, consent control, or blocklist, locate what backs it in code (`file:line`) or provider policy (URL):
   - **Real safety or intentional consent** (under-18 protection, anti-nudity rules, explicit likeness-consent models, provider moderation filters, upload caps): keep once as a plain fact at the enforcing control. Cut repeated warnings elsewhere.
   - **Performative friction or invented restriction** (a public-tool rights checkbox with no real requirement, an arbitrary brand or franchise string blocklist, a "no public figures" claim with no filter): cut, or raise as an open question when product intent is unclear.
   - **Unknown backing:** log as an open question.

   Done when every restriction, control, and blocklist cites its backing or sits in open questions.

4. **Find missing limits.** List real limits the product enforces that the copy omits (provider likeness rejections, file size caps, resolution or length ceilings, credit costs). Each becomes a finding stating the concrete limit where it applies. Done when enforced limits in code match what the surface states.

5. **Rewrite.** Turn each finding into a positive capability, a concrete limit, or a deletion. Delete decorative eyebrows unless they carry a concrete fact the heading lacks (a plan tier, status, version, or count). In image and video prompts, replace negated bans ("no celebrities, no NSFW, never impersonate") with positive visual descriptions, because generative models draw negated nouns. Done when every finding has an exact rewrite, deletion, or open question, and every rewrite passes `unslop`.

6. **Report or apply.** For an audit, output the findings table, category counts, and open questions. When asked to apply, edit the files, reread each changed surface end to end, and verify visually per the project's verification skill or `AGENTS.md`. Done when every finding is resolved or explicitly tracked as an open question.

## Categories

| Category | Looks like | Rewrite to |
|---|---|---|
| Moralizing | "Use responsibly." "Do not mislead anyone." Unasked ethics or fraud paragraphs. | Delete. |
| Permission lecture | Telling users to get consent, check copyright, or ask permission in pitch copy, FAQs, or tutorials. | Delete, or keep once at the enforcing consent control. |
| AI-disclosure nag | "Always label outputs as AI-generated." Agent rules forcing AI-disclosure lectures at delivery. | Delete unless required by a real platform integration. |
| Invented restriction | "No public figures." "Only original characters." Hardcoded third-party brand or franchise string blocklists in validators. | Delete unless backed (step 3). State backed filters as plain fact: "Uploads matching protected likeness filters are rejected." |
| Prompt disclaimer | Internal image or text prompts stuffed with "never impersonate real people", "keep it safe", or legal warnings. | Delete, or rewrite as positive visual direction. Keep genuine safety guards (such as under-18 protection) in code or dedicated rules. |
| Performative friction | CYA checkboxes or interrogations ("Confirm you own rights") added to utility tools without a product consent requirement. | Delete after confirming product intent (step 3). Keep intentional consent models (e.g., face-likeness consent) cleanly at the control. |
| Eyebrow chrome | Gray uppercase overlines or pill badges above headings that repeat the heading or name an obvious section (`HOW IT WORKS`, `PRICING`, `AI POWERED`). | Delete. Keep a kicker only when it adds a fact absent from the heading (tier, status, version, count). |
| Presumption | "A celebrity has not given you permission." "Saving a video does not make it yours." | Delete. Copy cannot know the user's rights. |
| Defensive framing | "An honest note." "No model guarantees." A strong example followed by a generic disclaimer. | Let the example stand. Answer a direct "no" plainly and name what helps. |
| Hedge | "May sometimes help." "Results can vary." Non-answer FAQs. | State the measured capability and exact limit: "Renders 1080p video up to 10 seconds." |
| Crowding | Terms-of-service clauses or safety walls taking pitch space. | Link to the legal page in the footer and return the section to the product. |
| Review nag | "Always inspect outputs before publishing" repeated across pages or skills. | Name once where errors actually cluster, or offer a single preview step at export. |

## Rewrite rules

- Lead with what the customer makes: "Turn a photo into a 10-second clip" beats "Explore AI-assisted video creation."
- State real limits as numbers or conditions: resolution, duration, credits, file types, rate limits, retention.
- Keep real pricing, privacy, data-handling facts, and intentional safety or consent gates. Those are product facts, not lectures.
- Preserve the product's voice; rewrite only the offending copy, prompt block, or chrome.
- Run `unslop` on every rewrite.

## Open questions

Send a finding to the user instead of guessing when the repo cannot settle it:

- restrictions or consent controls whose product intent or backend enforcement is unclear
- legal-posture copy outside legal pages ("Is it legal to...", "not legal advice") that may exist for ad policy or search intent
- hedges whose factual replacement requires an unrecorded number (latency, languages, payment methods)
- data-handling claims the codebase cannot verify ("Uploads are deleted after processing")

## Findings table

Use `n/a` in Enforcement for categories that state no restriction (eyebrows, hedges, nags, defensive framing).

| Location | Current | Category | Enforcement | Rewrite |
|---|---|---|---|---|
| `src/routes/index.tsx:42` | "Create responsibly. Only use images you own." | Moralizing, permission lecture | None found | Delete the line. |
| `src/components/pricing.tsx:18` | `<p className="uppercase tracking-widest">PRICING</p><h2>Pricing</h2>` | Eyebrow chrome | n/a | Delete the eyebrow `<p>`. |
| `prompts/portrait.txt:4` | "Never impersonate real people or celebrities." | Prompt disclaimer | None found | Delete; keep positive visual styling only. |
| `src/routes/tools/export.tsx:88` | Required `confirmRights` checkbox | Performative friction | Client checkbox only | Open question: required by legal, or remove? |

End every audit with counts per category and the open questions list.
