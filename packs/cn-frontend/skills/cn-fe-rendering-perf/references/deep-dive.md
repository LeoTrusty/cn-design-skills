# Rendering performance — deep dive

## Interview posture

"Measure, name the bottleneck class, fix that" beats listing memo APIs.

## INP anatomy (web.dev)

Total interaction latency ≈ **input delay** + **processing** + **presentation**.
Optimize the subpart that field/lab data shows is hot — not "add memo" blindly.

- Input delay: long tasks at startup / overlapping work.
- Processing: do the visual update first; defer spellcheck/save/analytics.
- Presentation: DOM size, layout thrash, CSS that forces sync layout.

## Virtualization vs pagination

| Lever | Fixes | Does not fix |
|-------|-------|--------------|
| Server pagination / cursor | Payload, parse, memory | Already-mounted DOM cost |
| Virtualization | DOM/layout/paint for long lists | Fetching the entire dataset |

Prefer **fetch less + virtualize** when both apply.

## Common false friends

- Lower render count with worse INP (main thread still blocked).
- `useMemo(() => a + b)` — compare cost > calc.
- `memo` on cheap leaves; unstable props defeat it.
- Virtualizing 20 rows of text.
- Virtualizing after downloading the whole table "because we might scroll".

## EVAL-ONLY

Reciting Virtual DOM diff algorithm without a budget or profile.

## Sources (validated)

| Source | Use | Strength |
|--------|-----|----------|
| web.dev Optimize INP | Subparts + yield | **Authoritative** |
| react.dev useMemo | When memo helps | **Authoritative** |
| 掘金/面试长列表文 | Drill phrasing | **Raw** |
