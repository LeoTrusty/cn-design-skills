# Routing — deep dive

## Interview drills

| Prompt | Design answer |
|--------|----------------|
| State in URL vs Redux? | Share/back/refresh → URL; else memory |
| Nested routes why? | Shared layout + clear IA, not folder fashion |
| Deep link broken? | Missing path identity or query filters |

## EVAL-ONLY

Memorizing file-based routing conventions without IA decisions.

## Rewrite vs redirect (edge)

- **Redirect:** browser URL changes. Use for auth bounce, permanent URL moves,
  user-visible locale changes.
- **Rewrite:** browser URL stable; server serves another path. Use for vanity,
  A/B, multi-tenant host→path. **Not** a login gate (users bookmark the wrong URL).

Edge gates must be **cheap** (cookie/session shape). Full role/DB checks belong
next to data and mutations. Return-path query params must be same-origin relative
only (open-redirect defense).

## SEO routing heuristics

Indexers primarily see the **first HTML response**. Public PDP/content →
SSR/SSG/ISR with real title/body; personalized bits client or noindex islands.
Prefer permanent redirects for URL moves. Soft-404 (200 + empty shell) is worse
than a real 404/410. Canonical + hreflang live in **page metadata**, not as the
only signal forged in the edge layer after opaque rewrites.

