# Structure lane

Look for a simpler way to represent the same behavior. Identify the branches, layers or duplicated state that would disappear and show why the remaining code covers the same callers.

- Can a better state model rule out invalid combinations? Check repeated conditions, casts and synchronization between copies of the same fact.
- Would moving logic to the owner of the data remove special cases or keep a feature out of shared code?
- If a module disappeared, would complexity vanish or spread across its callers? Use `codebase-design` for questions about module boundaries. Check whether a public interface exposes internals just for tests.
- Could the change reuse a project or platform capability? Leave simple duplication alone when extracting it would add a concept without simplifying callers.

Respect project conventions. A different arrangement of the same complexity is a preference.
