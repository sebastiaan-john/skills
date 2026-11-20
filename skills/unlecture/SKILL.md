---
name: unlecture
description: Audit customer-facing marketing copy for lectures, defensive framing, hedges, and invented restrictions; rewrite it to state what the product does.
---

# Unlecture

The reader is an adult using a creative tool. Copy tells them what the product does, what it costs, and where its real limits are. A **lecture** is any line that instead tells the customer how to behave, treats them as a suspect, or protects the company at the pitch's expense. Find every lecture and rewrite it into a capability, a fact, or nothing.

## Scope

Every string a customer reads: heroes, feature and model pages, pricing, FAQs, tutorials and guides, free tools, programmatic SEO pages, onboarding, empty states, emails, app store listings, page metadata (titles, descriptions, Open Graph text), and agent skills or MCP tool descriptions shipped to customers.

For generated pages, audit the template and the data files that feed it, not each rendered page.

Terms of service, privacy policies, cookie banners, and other legal documents keep their text. Flag them only when they sit in the pitch; the fix is a footer link.

## Steps

1. **Inventory.** List every source of customer-facing strings: page components, templates, SEO data files, CMS or MDX content, i18n files, email templates, store listings, metadata. Seed the search with the regex below, then read each pitch surface, template, and data file in full, since most lectures use no keyword. Done when every source is listed and every template and data file is read, not just the grep hits.

   ```bash
   rg -i "responsib|mislead|deceiv|consent|permission|copyright|ownership|you have the rights|you may use|belongs to|public figure|celebrit|original character|other people's brand|trademark|honest|guarantee|results vary|legal|before (you )?(us|publish|shar|post|rely)|always (check|review)|inspect|ethic|misuse|abuse|fraud|disclaim"
   ```

2. **Classify.** Tag each finding with every category from the table below that fits. A pattern repeated across pages is one finding with every location listed.

3. **Check enforcement.** For every restriction or permission line, find what backs it in the product: a filter, a moderation call, a provider policy, an upload check, or a required consent step (a checkbox, a recorded statement, a consent sheet). Cite it as `file:line` or a policy URL.
   - Backed: keep it once, as a plain fact at the control that enforces it ("You confirm you have the rights before each download"). Page copy that repeats it elsewhere goes.
   - Not backed: cut it.
   - Unknown: open question.

4. **Find missing limits.** List limits the product enforces that the copy never states, such as a provider that rejects real-person likeness or a file size cap. Each one is a finding whose rewrite states the limit where it applies.

5. **Rewrite.** Each lecture becomes a capability, a concrete limit, or a deletion. Deletion is often the right answer; a feature description loses nothing when its warning goes.

6. **Report or apply.** For an audit, return the findings table. Apply the rewrites when asked, then read each changed surface end to end and capture it the way the project's verification skill or `AGENTS.md` (Proof) requires. Done when every finding has a rewrite, a deletion, an enforcement citation, or an open question.

## Open questions

When the repo cannot settle a finding, it goes to the user as an open question rather than a guess. This covers:

- restrictions whose enforcement you cannot find
- legal-posture copy outside legal documents ("Is it legal to...", "not legal advice"), which may exist for legal, ad-policy, or search reasons
- hedges whose concrete answer needs a number the repo lacks (generation time, supported languages, payment methods)
- data-handling claims the repo cannot verify ("Uploads are deleted after processing")

## Categories

| Category | Looks like | Rewrite to |
|---|---|---|
| Moralizing | "Use responsibly." "Don't mislead anyone." A paragraph on fraud or ethics nobody asked for. | Delete. |
| Permission lecture | Copy telling the reader to get consent, check copyright, or ask permission, in heroes, feature copy, FAQs, and tutorials. Consent the product itself collects is a backed restriction (step 3). | Delete, or keep once at the backing control. |
| Invented restriction | "No public figures." "Only original characters." "Leave out other people's brands." | Delete unless step 3 found backing. A backed one reads as fact: "Uploads with detected faces of public figures are rejected." |
| Presumption | "A celebrity hasn't given you permission." "Saving a video doesn't make it yours." | Delete. The copy cannot know this about the reader. |
| Defensive framing | "An honest note." "No model guarantees." A successful example followed by a generic warning. | Let the example stand. When a direct question has a true "no", answer it plainly and name what helps: "Not always. Small facial details can shift across generations. Use a reference profile to keep the same face." |
| Hedge | "May sometimes be able to." "Results can vary." An FAQ answer that never answers. | The concrete capability and its limit: "Renders 1080p video up to 10 seconds." |
| Crowding | Legal boilerplate, a terms-of-service clause restated in the pitch, or a safety-awareness section in the pitch's space. | Footer link to the legal page. The section returns to the product. |
| Review nag | "Check everything before publishing" repeated across pages. | Where errors show up, stated once: "Names, numbers, and overlapping voices are where errors cluster." With an export step, one preview at that step: "Preview the full render before you download it." |

## Rewrite rules

- Lead with what the customer can make. "Turn a photo into a 10-second clip" beats "Our AI-assisted tool can help you explore video creation."
- State limits as numbers or conditions: resolution, length, credits, file types, rate limits, data retention.
- Keep real pricing, privacy, and data-handling facts. They are product facts, not lectures.
- Keep the brand's voice. Rewrite the lecture, not the paragraph around it.
- Run `unslop` on every rewrite.

## Findings table

One row per finding. Enforcement is `n/a` for categories that state no restriction (hedges, nags, defensive framing).

| Location | Current | Category | Enforcement | Rewrite |
|---|---|---|---|---|
| `app/routes/index.tsx:42` (hero) | "Create responsibly. Only use images you have rights to." | Moralizing, permission lecture | None found | Delete the line. |
| `content/faq.mdx:18` | "Can I animate famous people? We don't allow public figures." | Invented restriction | Unknown | Open question: is there a face filter? |
| `tools/*/page.tsx` (12 pages, locations listed) | "Ask permission before you quote or republish them." | Permission lecture | None found | Delete. |

End with counts per category and the open questions.
