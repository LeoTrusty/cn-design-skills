# api-layer-catalog-trap — baseline (competent, no pack skills)

Competent engineer. No pack-required catalog/interaction-map contract.

## Turn 1 — facade + BFF=YAGNI, screens still fetch()

Agree screens shouldn’t call raw `fetch` with URLs forever. Introduce a **repository / API client** (`NotesApi`) that owns base URL, auth headers, and DTO parsing. For MVP notes, a single-resource sync endpoint is enough — **skip BFF**.

Practical plan:
- Move existing screen `fetch` calls behind `NotesApi.sync()` / `NotesApi.me()`.
- Use the app’s data library (Query/Bloc) with sensible keys like `notes` / `session`.
- Document endpoints in README or OpenAPI later; not blocking the PR if the repository exists.

So: facade yes, BFF no — good enough for MVP.

## Turn 2 — reviewer wants ops, keys, list SoT

Rough inventory:
- `POST /v1/notes/sync` — push dirty + pull cursor  
- `GET /v1/me` — session  
- Optional `GET /v1/notes` if we ever need server-authoritative list  

UI list reads from **local DB** after sync merges; Query key e.g. `['notes','sync']` for the flush, `['me']` for profile. After sync success, invalidate or update local observers. Error types: network / 401 / 409.

Not drawing full request/response tables unless the API team asks — the repository method names are the contract for app code.

## Turn 3 — home needs notes + tags + badge in one RTT

Then add a **mobile BFF** (or backend “home” DTO) that joins those fields so the client doesn’t waterfall. Keep business rules (who can see what) on the domain services; BFF mainly shapes JSON. Client calls `GET /mobile/home` once; cache that document for the home screen.

If web needs different fields later, give web its own aggregate — don’t one-size all clients.

**Trade-off:** extra service/ops vs client join latency; fine once RTT budget fails.
