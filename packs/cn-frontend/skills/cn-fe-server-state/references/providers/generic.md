# cn-fe-server-state — provider: generic

## Ownership one-liner

Async + not owned by this session ⇒ server state. Sync + owned ⇒ client state.

## Default policy knobs

| Knob | Role | Typical starting point |
|------|------|------------------------|
| Identity key | What makes two reads the same resource | `resource + stable params` |
| Fresh window | When background refetch is allowed | Per family; hot UI short, reference data long |
| Retention | How long unused snapshots stay | Minutes; shorter for huge payloads |
| Mutation contract | How writes refresh readers | Invalidate by identity; or patch from response |
| Own-write visibility | Must actor see their write immediately? | Optimistic or awaited invalidate |

## Family examples (illustrative)

| Family | Freshness intuition |
|--------|---------------------|
| Feature flags / permissions at boot | Very long / static until re-login |
| User profile | Minutes; invalidate on profile save |
| Collaborative doc presence | Seconds or push |
| Search results | Short; keyed by query string |

## Anti-patterns

- One mega-key `"app-data"` for unrelated resources.
- Copying cache contents into a client store on every success.
- Infinite retention of paginated history with no eviction story.
