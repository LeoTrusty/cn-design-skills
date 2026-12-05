# cn-fe-data-fetching — provider: generic

## Choreography checklist

1. Critical-path graph (nodes = fetches, edges = dependencies).
2. Parallelize independent nodes; collapse chains via BFF when latency budget fails.
3. Identity key includes every input that changes the response.
4. Volatile inputs: debounce UI → stable key; abort superseded requests.
5. Mutations: list invalidated identities; prefer response patch when shape known.
6. Bound retries to idempotent reads; never amplify 4xx.

## Pagination shapes

| Shape | Use when |
|-------|----------|
| Offset/limit | Stable small catalogs; admin tables |
| Cursor | Feeds; insertions while scrolling |
| Infinite append | Mobile-like continuous scroll |
| Windowed pages | Jump-to-page UX |

Pair with render virtualization only when DOM/work is the bottleneck — fetching
less is still the first lever.
