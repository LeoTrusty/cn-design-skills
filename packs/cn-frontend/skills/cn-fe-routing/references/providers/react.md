# cn-fe-routing — provider: react

## React Router

- Layout routes + `<Outlet>` for shells.
- `loader`/`action` for route-triggered fetch (still model as server state).
- `errorElement` for route errors; search params via `useSearchParams`.

## Next.js App Router

- Folder segments = nested layouts (`layout.tsx`).
- `page.tsx` for leaves; `loading.tsx` / `error.tsx` / `not-found.tsx`.
- Soft navigation + intercepting routes for modal patterns.
- Prefer `searchParams` for shareable filters; avoid stuffing client stores.

## Fork reminder

Layout nesting and URL partition in `SKILL.md` remain valid without RR/Next names.

## Next.js Proxy / Middleware (App Router)

Next.js 16 renames Middleware → **Proxy** (`proxy.ts`); behavior is the same class
of edge gate. Prefer `next.config` `redirects`/`rewrites` for static rules; use
Proxy when the decision needs request data.

| Intent | Prefer |
|--------|--------|
| Login / deny bounce | `NextResponse.redirect` + safe `from` path |
| Vanity / zone path | `rewrite` or config `rewrites` (multi-zones) |
| Authz for mutations | Server Action / DAL — **not** Proxy alone |
| Matcher | Exclude `_next/static`, images, `public`; keep constants |

Limitations (docs): Proxy is not for slow fetches / full session DB; `use cache`
and fetch cache options do not apply there. Server Function POSTs follow the
page route — excluding a path from the matcher also skips Proxy on those POSTs.

Multi-zones: unique path prefixes + `assetPrefix`; route with config rewrites to
each zone origin; Proxy only when routing needs a **runtime** decision. Soft nav
inside a zone; **hard nav** across zones — colocate frequent journeys.

