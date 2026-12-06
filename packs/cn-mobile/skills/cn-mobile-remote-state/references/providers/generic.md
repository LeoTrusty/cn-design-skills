# cn-mobile-remote-state — provider: generic

## Ownership one-liner

Async + not owned by this session ⇒ remote state. Sync + owned ⇒ client state.
Durable queue / conflict ⇒ escalate to `cn-mobile-offline-sync`.

## Default policy knobs

| Knob | Role | Typical starting point |
|------|------|------------------------|
| Identity key | What makes two reads the same resource | `resource + stable params` |
| Fresh window (`staleTime`) | When background/foreground refetch is allowed | Per family; hot UI short, reference data long |
| Retention (`gcTime`) | How long unused snapshots stay **in memory** | Minutes; shorter for huge payloads |
| Mutation contract | How writes refresh readers | Invalidate by identity; or patch from response |
| Own-write visibility | Must actor see their write immediately? | Optimistic or awaited invalidate |
| Disk dehydrate | Cold TTID shell / survive kill? | Critical keys only + **maxAge** on hydrate |
| Tier map | Memory vs disk vs outbox vs image vs HTTP | Draw explicitly; never collapse |

## Family examples (illustrative)

| Family | Freshness intuition |
|--------|---------------------|
| Feature flags / permissions at boot | Long / until re-login or flag refresh |
| User profile | Minutes; invalidate on profile save |
| Collaborative presence | Seconds or push |
| Search results | Short; keyed by query string |
| Offline-editable draft + server entity | Client draft + remote identity; sync owns merge |

## Anti-patterns

- One mega-key `"app-data"` for unrelated resources.
- Copying cache contents into a client store on every success.
- Infinite retention of paginated history with no eviction story.
- Treating disk cache as strongly consistent without age / SWR on resume.
- Collapsing outbox / HTTP Cache-Control / query dehydrate into one “cache”.
- One global staleTime; or assuming staleTime == gcTime.
