# Distill P0+P1: architecture ship path (2026-12)

**allow-new-block:** yes (P1) · **sources:** web.dev HTTP cache/CDN/security/Trusted Types/RUM/a11y focus; OpenFeature-style flag lifecycle (heuristic for governance)

## P0 → existing blocks

| Claim | Landing |
|-------|---------|
| Cache layers: fingerprinted immutable assets ≠ CDN HTML/JSON ≠ Query/SW | scaling + data-fetching + ux-budget |
| BFF aggregates/shapes/secures client view; not business rules / not only auth | data-fetching (+ scaling ladder) |
| Form draft client; validate at boundary; mutation idempotent + conflict UX | client-state + data-fetching + error-ux |
| i18n: catalogs/ICU, RTL/logical CSS, locale chunks, URL locale | routing + view-composition |
| Offline/SW: explicit scope; cache owners distinct | error-ux + server-state |

## P1 → new blocks

| Block | Owns |
|-------|------|
| cn-fe-observability | RUM CWV, errors+sourcemaps, release id, alerts |
| cn-fe-web-security | CSP/Trusted Types, sinks, secrets never in bundle, cookie/CORS ≠ authz |
| cn-fe-a11y | focus/keyboard, names, live regions, reduced-motion pairing |
| cn-fe-feature-flags | release/experiment/ops classes; owner+expiry; flag≠authz |

## REJECT
- CI YAML encyclopedia; security header trivia without decisions; Next checklist as generic default
