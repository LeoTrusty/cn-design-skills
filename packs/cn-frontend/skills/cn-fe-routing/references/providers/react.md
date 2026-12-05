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
