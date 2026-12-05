# Local / IDE — runtime & cost

## Defaults

- Show users rough token/$ estimates when using paid APIs.
- Prefer local retrieval over stuffing the repo into context.
- Cancel in-flight requests on user stop; don't bill abandoned streams if API allows.
- Cache embeddings/indexes on disk carefully (invalidate on file change).
- Optional local small models for ranking/routing if quality OK.

## Stress notes

- Background agents × many windows → global concurrency cap.
- Huge diffs in context → summarize + link to file tools.
