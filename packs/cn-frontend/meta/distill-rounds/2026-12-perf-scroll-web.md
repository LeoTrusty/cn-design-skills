# Distill: perf / scroll / visibility / media (2026-12)

**Pack:** cn-frontend · **allow-new-block:** no · **sources:** web.dev / MDN / WAI-ARIA APG (authoritative); Addy Osmani infinite-scroll (heuristic)

## Validate (ACCEPT → land)

| Claim | Strength | Landing | Fork | Sources |
|-------|----------|---------|------|---------|
| LCP media must be HTML-discoverable; never `loading=lazy` on LCP; `fetchpriority=high` / preload when CSS-bg | default | ux-budget + rendering-perf | generic | web.dev optimize-lcp, fetch-priority |
| Fonts: preload critical; `font-display`; matched fallback / size-adjust to cut CLS | default | ux-budget | generic | web.dev optimize-cls |
| Resource hints: `preconnect` only critical origins (few); `dns-prefetch` weaker; `preload` = known-needed soon | default | ux-budget | generic | web.dev third-party JS |
| Third-party: async/defer; facade + click-to-load; preconnect on intent | default | ux-budget (+ rendering mount) | generic | web.dev embed-best-practices |
| Visibility ladder: `content-visibility` (render skip) ≠ IO mount (JS/network) ≠ virtualize (DOM window) | default | rendering-perf | generic | web.dev content-visibility, IO |
| IO: use for load/mount/analytics; NOT scroll-linked animations (stale, idle callback) | default | rendering-perf | generic | web.dev IntersectionObserver |
| `contain-intrinsic-size` with content-visibility to avoid scrollbar/CLS | default | rendering-perf | generic | web.dev content-visibility |
| Compositor-only `transform`/`opacity`; spare `will-change`; `prefers-reduced-motion` | default | rendering-perf | generic | web.dev compositor + reduced-motion |
| Yield long tasks after visual update; idle for non-urgent | already partial → deepen | rendering-perf | generic | web.dev optimize-long-tasks / INP |
| List load ladder: paginate/cursor → load-more → infinite; infinite needs reserve space + avoid footer CLS | default | data-fetching (+ error-ux skeleton) | generic | Addy + CWV CLS |
| Infinite sentinel: IO + positive `rootMargin` to prefetch ahead | optional | data-fetching | generic | MDN IO rootMargin |
| Infinite/feed a11y: feed role / setsize when dynamic; virtualized lists need data-index posinset | optional | rendering-perf deep-dive (+ data-fetching stress) | generic | WAI-ARIA feed APG |
| History scroll restoration auto vs manual when app owns scroll | optional | routing | generic | MDN History.scrollRestoration |
| Lazy-mount feature island below fold via visibility | optional | view-composition + rendering | generic | composition of above |

## REJECT

| Claim | Why |
|-------|-----|
| New `cn-fe-scroll-interaction` skill | Options still fit rendering-perf / data-fetching / ux-budget |
| Pixel-perfect scroll parallax as default recipe | Anti-pattern under reduced-motion + IO latency |
| Memorize Virtual DOM / layer count trivia | EVAL-ONLY |
| Always promote every card with will-change | Explicitly warned against (web.dev) |
| Bot-UA-only locale / SEO tricks | Out of this distill scope |

## Landed files

- `cn-fe-rendering-perf` SKILL + deep-dive + providers
- `cn-fe-ux-budget` SKILL
- `cn-fe-data-fetching` SKILL + deep-dive
- `cn-fe-routing` SKILL (scroll restoration)
- `cn-fe-view-composition` SKILL (lazy-mount island)
- `cn-fe-error-ux` (infinite append CLS note)
- trigger-evals near-misses
