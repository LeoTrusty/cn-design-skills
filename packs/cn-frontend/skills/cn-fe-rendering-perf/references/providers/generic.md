# cn-fe-rendering-perf — provider: generic

## Bottleneck classes

| Class | Symptoms | First levers |
|-------|----------|--------------|
| Update fan-out | Typing re-renders whole page | Colocate state; split channels |
| Per-frame JS | Long tasks on interaction | Defer; simplify; memo hot pure work |
| DOM/layout | Scroll jank; huge node count | Virtualize; simpler rows; CSS containment / content-visibility |
| Off-screen mount | Below-fold islands cost startup | Viewport mount (IO); code-split |
| Load/parse | Slow TTI; large JS | Route/widget split; dep audit; third-party facades |
| Network | Empty UI waiting | Prefetch/BFF — hand off fetching skill |
| Motion jank | Scroll/animation stutter | Compositor-only props; fewer layers |

## Visibility ladder (quick)

1. Fetch less / paginate  
2. Lazy-mount near viewport (IO + reserved size)  
3. `content-visibility: auto` + `contain-intrinsic-size`  
4. Virtualize remaining rich rows  

## Virtualization rule of thumb

Consider when profiling shows list mount/update dominates **and** row count is
large (often hundreds+ of non-trivial rows). Prefer pagination/fetch less first
when the dataset itself is the cost.
