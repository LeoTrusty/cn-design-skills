# cn-fe-data-fetching — provider: react

## Mapping

| Pattern | React / ecosystem |
|---------|-------------------|
| API facade | Shared `api/` / `lib/data` client; components call hooks, not raw `fetch` URLs |
| Catalog → hooks | One op id → one `queryFn`/`mutationFn` (or RSC loader calling same client) |
| On-demand + dedupe | `useQuery` / SWR hooks keyed by identity |
| Dependent | `enabled: !!id` / nested keys |
| Prefetch | `queryClient.prefetchQuery` on link hover / router intent |
| Parallel | Multiple hooks / `useQueries` |
| Suspense | `useSuspenseQuery` + `<Suspense>` boundaries |
| Infinite | `useInfiniteQuery` + cursor pageParam |
| Race | key changes auto-supersede; AbortSignal in `queryFn` |
| Mutation | `useMutation` + `invalidateQueries` / `setQueryData` |
| BFF / loader-join | Next RSC `Promise.all` domain calls, or dedicated BFF route — still list ops in catalog |

## Anti-patterns

- `useEffect` + `fetch` + `useState` for shared remote data (reinvents cache).
- Putting every fetch in the root layout without boundaries (all-or-nothing spinner).
- `await` in one effect for independent resources.

## Next.js

- Prefer server fetch for first paint; client Query for post-hydrate interaction.
- Route `loading.tsx` / Suspense align with boundary strategy — don't double-spin.
