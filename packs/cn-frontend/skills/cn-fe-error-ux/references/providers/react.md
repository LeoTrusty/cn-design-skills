# cn-fe-error-ux — provider: react

| Concern | Mapping |
|---------|---------|
| Render isolation | `ErrorBoundary` (class or library) around optional islands |
| Route-level | Router `errorElement` / Next `error.tsx` |
| Loading UI | `<Suspense fallback>` aligned with skeleton geometry |
| Query errors | `isError` / `error` from Query/SWR → inline or section |
| Toasts | Global provider for session/offline — not field validation |

Expected async failures are **not** boundary throws — handle as data states.
Boundaries catch unexpected render/lifecycle throws.
