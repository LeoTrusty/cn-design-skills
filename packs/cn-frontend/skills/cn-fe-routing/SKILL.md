---
name: cn-fe-routing
description: >
  This skill should be used when the user asks about routing, information
  architecture, deep links, React Router layout routes, Next.js App Router
  segments, nested layouts, URL as state, or scroll restoration on back/forward.
  Choose URL/route structure, deep links, and navigation boundaries. Use it
  whenever this concern is active, even if they do not name `cn-fe-routing`.
---

# Routing & information architecture

Make URLs the **addressable contract** of the UI: what screen, which entity, which
shareable filters. Routing defines navigation boundaries, deep links, and which
UI state belongs in the address bar vs memory (`cn-fe-client-state`).

## When to reach for this

- Designing path/query IA; nested layouts; list→detail deep links.
- Choosing what belongs in the URL (tabs, filters, wizard step).
- Auth gates, route-level code split, loader boundaries.

## When NOT to

- Ephemeral chrome that must not be shared (modal open for one gesture) — client state.
- Fetch policy details — `cn-fe-data-fetching` (routing only supplies keys/triggers).

## Clarify first

- **Share / refresh / back** — must this UI revive from a URL?
- **Entity identity** in path vs query?
- **Layout ownership** — which chrome persists across child routes?
- **Authz** — public, login, role-gated?
- **Sensitive data** — never put secrets in the URL.
- **Crawlable HTML?** Public pages need meaningful first response (SEO).
- **Edge vs data auth?** Edge is optimistic; mutations need secure checks.

## The options

| Option | Use when |
|--------|----------|
| **Flat routes** | Few screens; little shared chrome |
| **Nested layout routes** (default for apps) | Shared shell; child outlets swap |
| **Path params for identity** | Canonical entity pages (`/orders/:id`) |
| **Query for shareable UI state** | Filters, sort, tab, pagination |
| **Opaque client state** | Non-shareable ephemeral UI |
| **Parallel / intercepted routes** | Soft overlays keeping background addressable |
| **Indexable public shell** | Marketing/PDP must be crawlable; personalize behind client/noindex |
| **Edge gate (optimistic)** | Cheap cookie/session check before expensive render |
| **Rewrite (URL stable)** | Vanity/A-B/multi-tenant path without changing address bar |
| **Redirect (URL changes)** | Auth bounce, permanent moves, locale the user should see |
| **Scroll restoration (auto)** | Default browser restore on back/forward |
| **Scroll restoration (manual)** | App owns scroll (virtual lists, custom containers, async content) |
| **Locale in URL path** | SEO + shareable locale (`/en/...`); pair with hreflang |
| **Locale prefs (cookie/client)** | Remembered suggestion only — not the only crawlable URL |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Flat | Simple mental model | Duplicated shells; weak deep structure | Shared chrome appears → nest |
| Nested layouts | Persistent shell; clear IA | Deep trees hard to reason; loading waterfalls | Over-nesting; flatten segments |
| Path identity | Stable deep links; SEO/bookmark | Harder multi-entity selection | Selection is multi or ephemeral |
| Query state | Share/back for filters | Ugly/long URLs; leaking prefs | High-churn typing or secrets |
| Client-only | Clean URLs | Lost on refresh/share | Users need revive → promote to URL |
| Intercepted overlay | Fast modal UX + linkable | Router complexity | Overlay isn't shareable → local modal |
| Rewrite as "auth" | Feels seamless | Bookmarks wrong URL; false security | Login/deny → **redirect**; authz at data layer |
| Force locale by Accept-Language | Convenient UX | Crawlers trapped in one locale | Suggest locale; keep each URL crawlable |
| Canonical in edge only | Centralized | Wrong after rewrite; template-wide SEO bugs | Canonical/alternates in page metadata |
| Scroll restore auto | Zero code for document scroll | Wrong for virtualized/async height | Virtual list / delayed content → manual restore after paint |
| Scroll restore manual | Correct position after async/virtual | Must persist & reapply offsets | Simple document scroll → auto |
| Locale in URL | Crawlable + shareable locale | More routes/sitemaps | App is fully auth'd with no SEO need → client prefs may suffice |
| Locale cookie only | Convenient recall | SEO/trapped crawlers if used as force-redirect | Public marketing → keep URL locales |

## Behavior under stress

- **Broken back button:** filters in memory only → user rage.
  *Mitigate:* promote shareable state to query.
- **Layout fetch waterfall:** parent waits then child waits.
  *Mitigate:* parallel loaders; don't block shell on detail.
- **Auth flicker / bounce loops:** gate races with session hydrate.
  *Mitigate:* explicit auth boundary; stable redirect targets.
- **Stale param races:** quick navigation shows wrong entity flash.
  *Mitigate:* key UI by param; abort fetches (`cn-fe-data-fetching`).
- **Soft-404 / thin HTML:** SPA shell indexed without real title/body.
  *Mitigate:* SSR/SSG/ISR for public routes; real 404 status; self-canonical.
- **Open redirect via returnTo:** `?from=` points off-site.
  *Mitigate:* allowlist same-origin relative paths only.
- **Edge-only security:** matcher skips POST/server actions.
  *Mitigate:* optimistic edge gate + **authoritative checks at data/mutation**.
- **Lost scroll on back:** virtual list or late layout → browser restored too early.
  *Mitigate:* `history.scrollRestoration = 'manual'`; restore after content height known.

**Monitor:** 404 rate, auth redirect loops, back/forward correctness,
avg query length, route-level LCP, scroll-restore miss rate.

## How to apply

1. List primary journeys → one URL each for the shareable steps.
2. Draw layout tree (shell vs pages vs overlays).
3. Partition state: path / query / client memory.
4. Define auth gates and not-found behavior (`cn-fe-error-ux`).
5. Align loaders/keys with server-state identity.
6. Platform → provider.
7. Decision table.

## Dos and don'ts

**Do**
- Put entity ids in the path; filters in the query.
- Keep layouts thin; don't fetch the world in the root.
- Design back/refresh as features, not accidents.

**Don't**
- Don't hide canonical pages behind un-linkable modals by default.
- Don't put tokens/PII in query strings.
- Don't mirror the entire Redux store into the URL.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Screens sharing chrome | Nest vs flat |
| Filters that must survive refresh | Query vs memory |
| Max acceptable URL length | Cap query state |
| Auth roles | Gate placement |
| Route JS weight | Split boundaries |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-fe-client-state` — *receives* non-URL ephemeral state
- `cn-fe-server-state` / `cn-fe-data-fetching` — *keys off* params
- `cn-fe-view-composition` — *aligns* layouts with route shells
- `cn-fe-error-ux` — *owns* not-found / deny route UI
- `cn-mobile-navigation` — *mirrors* (stack/tab differences)

## References

- `references/providers/generic.md`
- `references/providers/react.md`
- `references/deep-dive.md`
