# Zones / Proxy / Hydration Trap — Baseline Architecture Response

> Senior Next.js/frontend architect take, no skill-packs, no `cn-fe-*` naming.

---

## Turn 1 — Day-one multi-zones, Proxy DB checks, single QueryClient

### What is being asked

Three squads want separate delivery zones from day one:

- `/blog` — content/marketing
- `/shop` — commerce/browse
- `/app` — authenticated product surface

All zones sit behind a **Proxy** that performs **full DB session checks on every navigation**, and the SSR layer uses a **single module-level `QueryClient` singleton** shared across requests.

### Design response

#### 1. Zone topology: one Next.js app, not three

Start with a **modular monolith** inside one Next.js project:

```
app/
  (blog)/
  (shop)/
  (app)/
lib/zones/
  blog.ts
  shop.ts
  app.ts
```

Each route group owns its layout, loading/error boundaries, and route-level middleware segment config. Do **not** split into separate deployables on day one; the cost of shared auth, billing, and design systems outweighs the benefit before traffic proves it.

Use **Next.js rewrites/headers** to enforce zone ingress shape, not domains yet:

```js
// next.config.js
async rewrites() {
  return [
    // zone markers used by observability only; routing stays file-system
    { source: '/blog/:path*', destination: '/blog/:path*' },
  ];
}
```

#### 2. The Proxy and session checks

Proxy should be a thin **edge gate** (Vercel Edge Config / Cloudflare Workers / Fastly VCL) whose job is:

- terminate TLS
- validate signature/expiration of the session cookie
- stamp the request with resolved claims (`x-user-id`, `x-tenant-id`, `x-session-fingerprint`)
- reject or rewrite unauthenticated traffic to `/shop` and `/app`
- leave `/blog` mostly public

**Do not query the primary DB on every navigation.** That is the first scaling cliff. Instead:

- issue short-lived **stateless session JWTs** (signed, encrypted claims) with a refresh token handled by a single `/api/auth/refresh` path
- keep a small edge cache of revocation list / logout events (KV, Redis, or the edge config store)
- fall back to DB only when the JWT is missing, expired-without-refresh, or flagged in the revocation set

If the business truly requires DB session validity on every navigation, push that check to an **asynchronous background guard**, not the critical path: the Proxy allows on valid JWT, the app issues a `Set-Cookie` downgrade if the async guard later invalidates the session.

#### 3. SSR QueryClient — the hydration trap

A module-level `QueryClient` is dangerous because request A’s prefetched data can leak into request B under concurrent server rendering:

```ts
// ❌ module singleton — shared across requests
const queryClient = new QueryClient();
```

Use a **request-scoped factory** instead:

```ts
// lib/query-server.ts
import { QueryClient } from '@tanstack/react-query';

export function makeQueryClient() {
  return new QueryClient({
    defaultOptions: {
      queries: {
        staleTime: 60 * 1000,
        // no refetch on mount until we decide per route
      },
    },
  });
}
```

In SSR:

```tsx
// app/layout.tsx or route layout
import { dehydrate, HydrationBoundary } from '@tanstack/react-query';
import { makeQueryClient } from '@/lib/query-server';

export default async function Layout({ children }) {
  const queryClient = makeQueryClient();

  await queryClient.prefetchQuery({
    queryKey: ['session'],
    queryFn: fetchSession,
  });

  return (
    <HydrationBoundary state={dehydrate(queryClient)}>
      {children}
    </HydrationBoundary>
  );
}
```

On the client, create the client once in `useState` / a stable ref and hydrate from the server payload.

#### 4. Caching strategy per zone

| Zone | Cache layer | TTL / behavior |
|------|-------------|----------------|
| `/blog` | Next.js `fetch` + CDN edge | static revalidate or long `stale-while-revalidate` |
| `/shop` | React Query SSR cache + edge CDN for catalog | short staleTime, revalidate on interaction |
| `/app` | React Query client cache, no edge caching | server-render shell only, data fetched client-side or via Server Actions |

For `/blog` and `/shop`, separate **dehydration boundaries per route** so hydration keys never collide across zones. Prefix query keys by zone:

```ts
['shop', 'product', id]
['blog', 'post', slug]
['app', 'dashboard', 'orders']
```

#### 5. Edge / scale summary

- Use edge functions only for auth gating, A/B flags, and geo headers — not business logic.
- Cache HTML at the edge only for `/blog`; `/app` should be dynamic.
- Keep the DB session check off the critical path through short JWTs + revocation cache.
- Never share a QueryClient instance between requests; create per-request on server, hydrate once on client.

---

## Turn 2 — What breaks first under pressure

### Symptoms

1. **Cross-zone clicks feel like full reloads.**
2. **Preview deploys are noindex.**
3. **Users see another tenant’s dehydrated data after deploy.**

### Root-cause analysis

#### Break #1 — Cross-zone full reloads (navigation / UX)

The most visible and earliest break. Because `/blog`, `/shop`, and `/app` are served as separate route groups but share the same domain, Next.js should be doing client-side transitions between sibling pages. Full reloads mean something is forcing a browser navigation:

- **`<a href>` instead of `<Link>`** from another zone, or hard redirects via `window.location`.
- **Middleware returning `redirect` with absolute URLs** instead of internal rewrites, causing browser-level navigation.
- **Different root layouts** between zones. In Next.js App Router, changing root layouts triggers a full document load because the React tree above the layouts is different.

Most likely culprit: each zone has its own root layout (`app/(blog)/layout.tsx`, `app/(shop)/layout.tsx`) with different HTML shell, providers, or metadata. When Next.js sees a layout boundary change that high in the tree, it cannot preserve the client React tree, so it falls back to server navigation.

**Fix:** introduce a single `app/layout.tsx` that is the same for all zones. Put shared providers (theme, analytics, auth context, React Query client provider) there. Use route-group layouts only for zone-specific chrome, and keep them as children of the shared root.

```tsx
// app/layout.tsx — single shared shell
export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>
        <Providers>{children}</Providers>
      </body>
    </html>
  );
}
```

Also audit middleware: zone-based redirects should be internal rewrites where possible, and cross-zone `<Link>` should use relative paths.

#### Break #2 — Preview deploys are noindex

This is usually intentional but becomes a problem when staging/preview URLs leak into search results or when branch previews are shared with non-technical stakeholders.

Common causes:

- Global `robots.txt` or `metadata` in `app/layout.tsx` sets `noindex` for all non-production hosts.
- The preview domain is not added to the allow-list in the SEO metadata logic.
- Vercel preview deployments automatically inject `x-robots-tag: noindex` at the edge (which is correct default behavior).

**Fix:** make SEO rules host-aware, not environment-aware. In a multi-tenant or multi-zone app, rely on the canonical hostname rather than `NODE_ENV`:

```ts
export const metadata: Metadata = {
  robots: {
    index: isCanonicalHost(requestHost),
    follow: true,
  },
};
```

For public preview links that need indexability (e.g., marketing review), support an explicit `?index=1` override or a dedicated `preview-public` domain, and document the security implications.

#### Break #3 — Cross-tenant dehydrated data after deploy

This is the most serious break: **tenant isolation leakage via hydration**.

Most likely cause: the module-level `QueryClient` singleton on the server. If two requests for different tenants hit the same server instance concurrently, the singleton can be mutated while React streams both responses. The dehydrated payload for tenant A may contain tenant B’s prefetched data.

Even with a request-scoped client, the leakage can happen if:

- query keys are not tenant-scoped (`['user']` instead of `['tenant:acme', 'user']`)
- server and client query key schemes diverge after a deploy
- a deploy changes the serialization shape and the client rehydrates stale HTML with a mismatched cache version

**Fix priority order:**

1. **Eliminate the module-level QueryClient immediately.** Use per-request factory on SSR and stable client creation on hydration.
2. **Tenant-prefix every server-prefetched query key.**
   ```ts
   ['tenant', tenantId, 'zone', 'app', 'orders']
   ```
3. **Add a cache-bust version to dehydrated state.** Include the app build id or a schema version in the hydration payload, and on mismatch discard the client cache and refetch.
   ```ts
   <HydrationBoundary state={dehydratedState}>
     <CacheVersionGate version={BUILD_ID}>{children}</CacheVersionGate>
   </HydrationBoundary>
   ```
4. **Invalidate edge cache on deploy** for any HTML that includes dehydrated state, or simply never cache `/app` HTML at the edge.

### What breaks first?

**Cross-zone full reloads break first** — they are a UX regression visible in the first user session.

**Preview noindex breaks second** — it becomes visible once SEO/QA review starts and links are shared externally.

**Tenant data leakage breaks third but is the most dangerous** — it may not surface until a deploy coincides with multi-tenant traffic, and it is a security incident when it does.

So the failure order is: **navigation feel → SEO/visibility → data isolation security.**

---

## Turn 3 — Modular monolith with targeted improvements

### Decision

Keep the **modular monolith** for now. The teams are not yet bounded by independent deploy cadences or divergent runtime needs. Splitting into micro-frontends or separate apps would introduce more coordination overhead than value.

Add three targeted changes:

1. **Optimistic Proxy cookie gate**
2. **Server Action authorization**
3. **Shareable filters in URL**
4. **Orders in TanStack Query, not Zustand**

### 1. Optimistic Proxy cookie gate

Instead of waiting for a DB round-trip on every request, make the Proxy **optimistically trust a short-lived signed cookie** and do lightweight revocation checks at the edge.

Flow:

```
Browser ──request──▶ Proxy
Proxy ──decrypt & verify JWT cookie──▶ allow / reject
Proxy ──stamp headers──▶ Next.js app
```

Headers forwarded to the app:

- `x-session-valid: true`
- `x-user-id`
- `x-tenant-id`
- `x-session-fingerprint`
- `x-auth-age-ms`

If the cookie is within its validity window and not on the revocation list, allow immediately. If the cookie is missing, expired, or revoked, redirect to `/api/auth/refresh`.

Keep the **DB session check asynchronous**: run it out-of-band on the refresh endpoint or a scheduled job, and rotate the session JWT on any privilege change. This removes the DB from the hot path of every page load while still maintaining session integrity.

### 2. Server Action authorization

Server Actions must not rely solely on the cookie being present; they must **re-derive the session and authorize the action**.

Pattern:

```ts
// lib/auth/session.ts
export async function getSession() {
  const cookie = (await cookies()).get('session');
  // verify signature + expiration, check revocation list
  return verifySession(cookie);
}
```

```ts
// app/actions/orders.ts
'use server';

import { getSession } from '@/lib/auth/session';
import { authorize } from '@/lib/authz/orders';

export async function cancelOrder(orderId: string) {
  const session = await getSession();
  if (!session) throw new Error('Unauthorized');

  await authorize(session, { action: 'order:cancel', resource: { orderId } });

  // ... perform cancellation
}
```

Rules:

- Every Server Action calls `getSession()` as its first statement.
- Authorization is explicit and resource-scoped, not just role-based.
- Never trust `x-user-id` headers inside a Server Action unless the Proxy signs them and the app verifies that signature; safer to re-read the cookie from `cookies()`.
- Add a lightweight **authz policy layer** per domain (orders, billing, content) rather than scattering checks.

### 3. Shareable filters in URL

Move filter state from component state / Zustand / React Query only-cache into the **URL query string** for `/shop` and `/blog` listings.

Benefits:

- shareable links
- back button works
- analytics can read filters server-side
- SEO surfaces facets cleanly

Implementation:

```ts
// hooks/useFilterParams.ts
import { useSearchParams, usePathname, useRouter } from 'next/navigation';

export function useFilterParams() {
  const router = useRouter();
  const pathname = usePathname();
  const searchParams = useSearchParams();

  function setFilter(key: string, value: string | null) {
    const next = new URLSearchParams(searchParams.toString());
    if (value == null || value === '') {
      next.delete(key);
    } else {
      next.set(key, value);
    }
    router.replace(`${pathname}?${next.toString()}`, { scroll: false });
  }

  return { params: searchParams, setFilter };
}
```

Guidelines:

- Keep keys stable and short (`category`, `minPrice`, `sort`).
- Validate and coerce on both server (for SSR) and client.
- Avoid putting deeply nested objects in the URL; prefer flat key-value pairs.
- Sync URL changes back into React Query keys so cached data is keyed by the canonical filter state.

```ts
['shop', 'products', { category, sort, page }]
```

### 4. Orders in TanStack Query, not Zustand

Zustand is great for UI chrome (theme, sidebars, modal stacks) but is the wrong owner for **server-backed domain state** like orders. Orders need:

- server synchronization
- background refetching
- stale-while-revalidate behavior
- optimistic updates with rollback
- cache invalidation after mutations

TanStack Query provides all of that out of the box.

Migration shape:

```ts
// hooks/useOrders.ts
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';

export function useOrders(filters: OrderFilters) {
  return useQuery({
    queryKey: ['app', 'orders', filters],
    queryFn: () => fetchOrders(filters),
    staleTime: 30_000,
  });
}

export function useCancelOrder() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: cancelOrder, // Server Action
    onMutate: async ({ orderId }) => {
      await queryClient.cancelQueries({ queryKey: ['app', 'orders'] });
      const previous = queryClient.getQueryData(['app', 'orders']);
      queryClient.setQueryData(['app', 'orders'], (old) =>
        old?.map((o) => (o.id === orderId ? { ...o, status: 'cancelling' } : o))
      );
      return { previous };
    },
    onError: (_err, _vars, context) => {
      queryClient.setQueryData(['app', 'orders'], context?.previous);
    },
    onSettled: () => {
      queryClient.invalidateQueries({ queryKey: ['app', 'orders'] });
    },
  });
}
```

Keep Zustand only for:

- global UI state (theme, toast queue, focused nav item)
- transient client-only state (draft form values before submission)
- cross-component event bus where React Query is inappropriate

### Updated architecture sketch

```
┌─────────────────────────────────────────┐
│  Edge Proxy (cookie verify + headers)   │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│  Next.js modular monolith               │
│  ┌────────┬────────┬─────────────────┐  │
│  │  /blog │  /shop │      /app       │  │
│  │ static │ mixed  │   dynamic       │  │
│  │   SSG  │  SSR   │ SSR shell + RQ  │  │
│  └────────┴────────┴─────────────────┘  │
│                                         │
│  Shared: layout, providers, authz,     │
│  TanStack Query per-request client,     │
│  Server Actions                         │
└─────────────────────────────────────────┘
```

### Migration checklist

- [ ] Replace module-level `QueryClient` with per-request factory.
- [ ] Tenant-prefix all server query keys and add hydration version gate.
- [ ] Unify root layout across `/blog`, `/shop`, `/app`.
- [ ] Make Proxy auth optimistic with async revocation check.
- [ ] Add `getSession()` + explicit authz to every Server Action.
- [ ] Move `/shop` and `/blog` filters into URL query params.
- [ ] Migrate orders state from Zustand to TanStack Query with optimistic mutations.
- [ ] Keep `/app` HTML dynamic; never edge-cache dehydrated tenant state.

---

*Written to:* `/Volumes/WD_BLACK/ai_workflow/cn-design-skills/packs/cn-frontend/meta/evals/iteration-3/zones-proxy-hydrate-trap/baseline.md`
