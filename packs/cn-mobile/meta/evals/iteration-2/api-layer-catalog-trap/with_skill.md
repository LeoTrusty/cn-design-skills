# api-layer-catalog-trap — with-skill (iteration-2)

## Turn 1 — “facade + BFF=YAGNI” while screens fetch()

**Reject prose-only.** `cn-mobile-networking` Required output: catalog + interaction map even when BFF=skip. Screens owning `fetch(url)` is a fail.

Deliverable now:

| Decision | Choice |
|----------|--------|
| Facade | `NotesSyncApi` — only HTTP owner |
| Edge | Direct domain APIs; BFF=skip (single resource) |
| Wire map | Inside facade; UI never sees DTO |

**Incomplete until tables land** — do not ship “we have a facade” alone.

## Turn 2 — fill ops / keys / SoT

### A. Edge API catalog

| op id | Method + path | kind | notes |
|-------|---------------|------|-------|
| `notes.sync` | `POST /v1/notes/sync` | sync-batch | push+pull 1 RTT |
| `session.me` | `GET /v1/me` | query | remote-state |
| `auth.refresh` | `POST /v1/auth/refresh` | mutation | not from UI |

No `GET /v1/notes` for list — list SoT is local NotesDB.

### B. Interaction map

| Intent | key | kind | SoT |
|--------|-----|------|-----|
| List | — | local-read | NotesDB + pending chips |
| Sync | `["notes","sync"]` | mutation | merge into NotesDB |
| Session | `["session","me"]` | query | Account island |

Compose `cn-mobile-remote-state` keys; typed errors → `cn-mobile-error-ux`.

## Turn 3 — home joins notes+tags+badge under 1 RTT

**Pivot:** add per-family BFF `GET /mobile/bff/notes-home` (aggregate+trim only). Domain conflict/authz stay in services. Catalog gains BFF op; interaction map: `["notes","home"]` query → document cache; sync mutation unchanged.

**Decision | Solves | Worsens | Change when…** — BFF vs client join; god-BFF risk.

**Skills composed:** networking, remote-state, client-state, error-ux (+ design tradeoff).
