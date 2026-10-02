# Blast radius lane

What does this change break somewhere else? Listing callers is not the job; grep finds those in a second. The job is the breakage grep does not show: a changed contract a distant module relied on, a serialized shape another service parses, a default a caller assumed.

## Steps

1. Read the change, including what it does differently that the diff does not spell out.
2. Find the one fact it is safe because of. Most changes that look risky are safe because of a single fact, such as "this call only drops cache entries that are already dead". If that fact holds, most of the scary cases fall away at once. Prove this fact before listing other risks.
3. Look where grep stops. Read the source of the library being called, at its pinned version and any local patch. Work out when things run: microtasks, unmount and teardown, server versus client. Follow what a symbol search misses: JSON an API returns, a database column, a wire format, another language reading the same bytes, a feature flag, persisted local storage, code three hops downstream.
4. Prove the fact. Write a small script or test outside the repository that imports the same library the app ships and calls the exact function in question, run it, and report what happened.

## How sure are you

Report each safety fact with how far you proved it, on the evidence scale in the lane brief. A safety fact you could not get to "ran it" is reported as unproven, not as settled.

## What to return

Besides the findings: the one fact the change is safe because of, with its proof or marked unproven; risks you checked and cleared, with why; and the cheapest test or repro that would catch the real failure before merge. Cite real code only. A search that finds nothing is still an answer; never invent a caller or an API.
