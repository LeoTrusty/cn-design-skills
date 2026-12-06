# Rendering performance — deep dive

## Interview posture

"Measure, name the bottleneck class, fix that" beats listing memo APIs.

## INP anatomy (web.dev)

Total interaction latency ≈ **input delay** + **processing** + **presentation**.
Optimize the subpart that field/lab data shows is hot — not "add memo" blindly.

- Input delay: long tasks at startup / overlapping work / third-party sync.
- Processing: do the visual update first; defer spellcheck/save/analytics.
- Presentation: DOM size, layout thrash, CSS that forces sync layout.

## Visibility ladder (network → mount → paint → DOM)

| Lever | Defers | Does **not** defer | Prefer when |
|-------|--------|--------------------|-------------|
| Paginate / fetch less | Network + parse | Already-mounted DOM cost | Dataset itself is the cost |
| Viewport mount (IntersectionObserver) | JS execution + optional fetch | Paint once mounted | Below-fold islands/embeds |
| `content-visibility: auto` | Style/layout/paint of off-screen **mounted** trees | Network / JS download | Huge static sections already in DOM |
| Virtualize / window | DOM node count | Fetching whole dataset | Hundreds+ rich rows in one scrollport |

**IO notes (web.dev / MDN):** one observer, many targets; positive `rootMargin` to
prefetch *before* visible; callbacks are idle/async — **not** for scroll-scrub
animations. Pair mounts with reserved size to protect CLS.

**content-visibility notes:** set `contain-intrinsic-size` to avoid scrollbar
jump; avoid DOM APIs that force layout on skipped subtrees.

## Virtualization vs pagination

| Lever | Fixes | Does not fix |
|-------|-------|--------------|
| Server pagination / cursor | Payload, parse, memory | Already-mounted DOM cost |
| Virtualization | DOM/layout/paint for long lists | Fetching the entire dataset |

Prefer **fetch less + virtualize** when both apply. For virtualized a11y, set
`aria-posinset` / `aria-setsize` from **data index**, not DOM window index
(WAI-ARIA / accessible virtual list guidance). Feeds that auto-append may use
the ARIA `feed` pattern when reading-mode load contracts matter.

## Motion / compositor

- Animate **transform** and **opacity** when possible (compositor-only).
- `will-change` on few measured elements, preferably temporarily — not `*`.
- Gate decorative / scroll-driven motion with `prefers-reduced-motion: reduce`
  and demote layers (`will-change: auto`).

## LCP media (pairs with `cn-fe-ux-budget`)

LCP resource should be discoverable in the initial HTML. Do not put
`loading="lazy"` on the LCP image; prefer `fetchpriority="high"` and preload
when the LCP is a CSS background.

## Common false friends

- Lower render count with worse INP (main thread still blocked).
- `useMemo(() => a + b)` — compare cost > calc.
- `memo` on cheap leaves; unstable props defeat it.
- Virtualizing 20 rows of text.
- Virtualizing after downloading the whole table "because we might scroll".
- IntersectionObserver-driven parallax.
- Blanket `will-change: transform` on every card.

## EVAL-ONLY

Reciting Virtual DOM diff algorithm without a budget or profile.

## Sources (validated)

| Source | Use | Strength |
|--------|-----|----------|
| web.dev Optimize INP / long tasks | Subparts + yield | **Authoritative** |
| web.dev content-visibility / IO | Visibility ladder | **Authoritative** |
| web.dev compositor props / reduced-motion | Motion | **Authoritative** |
| web.dev Optimize LCP | Media discovery | **Authoritative** |
| react.dev useMemo | When memo helps | **Authoritative** |
| WAI-ARIA feed / virtual list a11y | Feed/window contracts | **Authoritative** |
| 掘金/面试长列表文 | Drill phrasing | **Raw** |
