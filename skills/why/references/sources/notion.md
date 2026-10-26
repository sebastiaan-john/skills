# Notion Docs

Notion holds the long-form "why" from before the code: PRDs, specs and RFCs, ADRs, design-review notes, postmortems, runbooks that explain defensive code, and strategy docs. A significant feature usually has a doc.

## How to search it

Use the Notion MCP.

1. **Keyword searches with `notion-search`.** Try:
   - The feature name
   - Key symbols / class names from the target code
   - Author handles (design docs are often authored before the code lands)
   - Error strings or user-visible terms
   - Time-bounded queries if you know when the code shipped
2. **Fetch candidate pages with `notion-fetch`.** Read the full content, not the preview; rationale is often buried mid-document.
3. **Follow backlinks and child pages.** Design docs often have sub-pages for alternatives considered, appendices, or implementation notes.
4. **Check related databases.** `notion-query-data-sources` and `notion-query-meeting-notes` can surface meeting notes that discussed the decision.
5. **Search author-specific spaces.** A PR author's personal notebook may hold exploratory thinking that preceded the code.

## What good evidence looks like here

- A PRD with a "Problem statement" or "Motivation" section that matches the target code's purpose
- An "Alternatives considered" or "Rejected approaches" section
- A postmortem that names the target code as the fix for a specific incident
- Meeting notes that record "we decided X because Y" and match the PR's author and date range
- An ADR filled out non-trivially (status, context, decision, consequences)

## Common pitfalls

- **Plan versus reality.** Specs are often written before implementation and never updated. When the doc says X and the code does Y, record the divergence as a contradiction.
- **Boilerplate templates.** A required "Why" section is often fluff. Look for specificity.
- **Unlinked docs.** The most relevant doc may not be linked from anywhere. Broad keyword searches help.
- **Multiple drafts.** Find the finalized or most recently updated doc. Check dates.
- **Access-restricted pages.** Record an inaccessible page as a gap.

## What to return

Per doc, beyond the excerpt, location, author, and date: title, URL, page section, last-updated date, linked pages worth citing, and whether it was finalized or a draft.
