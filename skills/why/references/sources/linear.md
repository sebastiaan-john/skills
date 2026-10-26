# Linear Tickets

Linear usually holds the product and business layer: "customer X asked" or "this is for the Q3 compliance initiative". Rationale sits in issue descriptions, comments, parent issues, labels, and project docs.

## How to search it

Use the Linear MCP.

1. **Start with linked tickets.** If the seed commits or PRs reference ticket IDs (e.g., `ENG-1234`, `[BUG-567]`), fetch those first with `get_issue`. Read the full issue including comments.
2. **List related issues by keyword.** Use `list_issues` with text search for the feature name, key symbol, or business term. Try multiple phrasings.
3. **Walk the issue tree.** If you land on a sub-issue, fetch its parent. Sub-issues are tactical; parents often carry the "why."
4. **Read project docs.** If the issue belongs to a project, use `get_project` and check attached docs. Specs and rationale are most often captured there.
5. **Check labels and milestones.** Labels hint at the category of motivation (customer-request, incident-followup, compliance). Milestones tie work to deadlines.

## What good evidence looks like here

- An issue description stating the business problem: "Customer Acme needs X because of their SOC2 audit"
- A comment recording a decision: "We went with approach B because A would require touching the billing service"
- A parent issue titled like an initiative: "Q3 Enterprise Readiness" or "Reduce Payment Failures"
- An attached PRD or spec
- Labels like `customer:acme`, `incident-followup`, `compliance`, `perf-regression`

## Common pitfalls

- **Scope drift.** The referenced ticket may have been closed and reopened with a different scope. Read the whole history.
- **Mechanical templates.** Boilerplate "Why" sections ("improve user experience") are probably not a real answer.
- **Stale tickets.** Old tickets often reflect a plan that changed. Compare their dates with the code's ship date.
- **Closed-as-duplicate chains.** Follow duplicate-of relationships back to the canonical ticket.
- **Private workspace content.** Record an inaccessible issue as a gap.

## What to return

Per ticket, beyond the excerpt, location, author, and date: ticket ID and title, labels, parent issue, project, and created and closed dates.
