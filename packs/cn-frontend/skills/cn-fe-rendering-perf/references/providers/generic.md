# cn-fe-rendering-perf — provider: generic

## Bottleneck classes

| Class | Symptoms | First levers |
|-------|----------|--------------|
| Update fan-out | Typing re-renders whole page | Colocate state; split channels |
| Per-frame JS | Long tasks on interaction | Defer; simplify; memo hot pure work |
| DOM/layout | Scroll jank; huge node count | Virtualize; simpler rows; CSS containment |
| Load/parse | Slow TTI; large JS | Route/widget split; dep audit |
| Network | Empty UI waiting | Prefetch/BFF — hand off fetching skill |

## Virtualization rule of thumb

Consider when profiling shows list mount/update dominates **and** row count is
large (often hundreds+ of non-trivial rows). Prefer pagination/fetch less first
when the dataset itself is the cost.
