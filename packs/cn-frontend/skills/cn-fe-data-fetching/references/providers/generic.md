# cn-fe-data-fetching — provider: generic

| Knob | Starter | Notes |
|------|---------|-------|
| API facade | One data client / repository boundary | Views never build URLs |
| Edge catalog | Every client/loader-facing op: path + kind + wire | BFF=skip ⇒ list Direct (+ loader-join if RSC) |
| Interaction map | key / query·mutation / enabled / stale / onSuccess | TanStack vocabulary; SoT explicit |
| Wire DTO map | At facade; cache domain/normalized | Pair `cn-fe-server-state` |
| BFF vs direct vs RSC join | Direct / loader-join first; BFF when multi-client shape or post-hydrate waterfall | Gateway ≠ BFF |

## Choreography checklist

1. Critical-path graph (nodes = fetches, edges = dependencies).
2. Write **Edge API catalog** + **Interaction map** before picking libraries.
3. Parallelize independent nodes; collapse chains via BFF / server join when latency budget fails.
4. Identity key includes every input that changes the response.
5. Volatile inputs: debounce UI → stable key; abort superseded requests.
6. Mutations: list invalidated identities; prefer response patch when shape known.
7. Bound retries to idempotent reads; never amplify 4xx.

## Pagination shapes

| Shape | Use when |
|-------|----------|
| Offset/limit | Stable small catalogs; admin tables |
| Cursor | Feeds; insertions while scrolling |
| Infinite append | Mobile-like continuous scroll |
| Windowed pages | Jump-to-page UX |

Pair with render virtualization only when DOM/work is the bottleneck — fetching
less is still the first lever.
