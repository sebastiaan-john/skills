# Security lane

Can an attacker or an unauthorized user reach something they should not through this change? Trace each issue through the code. Show the input path for "this could be an injection vector", or mark the finding uncertain.

- User input reaching a dangerous sink (SQL, shell, `eval`, `innerHTML`, file paths, URLs for server-side fetches) without validation or escaping. Show the path from input to sink.
- Authentication and authorization: new endpoints, server actions, mutations, or queries that skip the check the neighbors perform. Check that authorization covers the specific record, not only the logged-in state.
- Secrets in code, logs, error messages, client bundles, or URLs.
- Time-of-check to time-of-use gaps in security-critical paths.
- Data exposure: responses or client props that serialize more fields than the caller needs.
- Untrusted content treated as instructions: text from issues, comments, web pages, or model output passed to a shell, a query, or an agent prompt.
- Changed dependencies: a new package, a version jump, or an install script. Note what it runs and who maintains it.

Mark each finding with the attacker, the entry point, and what they gain.
