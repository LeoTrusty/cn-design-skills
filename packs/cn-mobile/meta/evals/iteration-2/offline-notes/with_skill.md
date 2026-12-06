# offline-notes — with-skill (iteration-2)

Multi-turn answer under pack skills. Seeded from `docs/design/smoke-offline-notes.md` + post-distill contracts.

## Turn 1

### Clarify · `cn-mobile-requirements-scoping`

Offline-first personal notes; iOS+Android; **Outbox** (not read-cache); two devices; out of scope: CRDT cursors, watchOS.

### Budgets · `cn-mobile-ux-budget`

| Gate | Target | Forces |
|------|--------|--------|
| Cold **TTID** (first frame / list shell) | ≤ ~2.0s mid-tier | Local DB open; no sync SDK before paint |
| Cold **TTFD** (list interactive) | ≤ 2.5s | Shell from NotesDB; defer analytics |
| Typing | no jank | Local draft; no per-keystroke store fan-out |

### Ownership · `cn-mobile-client-state` + `cn-mobile-remote-state` + `cn-mobile-offline-sync`

| Data | Tier |
|------|------|
| Selection / IME buffer | client |
| Note working copy | local NotesDB (offline working copy) |
| Sync intents | **outbox** + clientRequestId |
| session / cursor | remote-state (disk+age) |

**Cache-tier map:** client ≠ remote memory ≠ disk dehydrate ≠ outbox. List SoT = NotesDB, not a remote `notes.list` query.

### Shell · `cn-mobile-navigation` + `cn-mobile-screen-composition`

Notes | Settings tabs; `/notes/:id` in route; shell does **not** fetch.

### 接口交互层 · `cn-mobile-networking`（BFF=skip still required）

Facade `NotesSyncApi` only.

**A. Edge API catalog**

| op | path | kind |
|----|------|------|
| `notes.sync` | `POST /v1/notes/sync` | sync-batch |
| `session.me` | `GET /v1/me` | query |
| `auth.refresh` | `POST /v1/auth/refresh` | mutation |

**B. Interaction map**

| Intent | key | kind | SoT |
|--------|-----|------|-----|
| List/editor | — | local-read | NotesDB + outbox chips |
| Save | — | local-write → outbox | NotesDB |
| Sync | `["notes","sync"]` | mutation | merge acks/pulls |
| Session | `["session","me"]` | query staleTime 5m | Account |

### Lifecycle / error · `cn-mobile-app-lifecycle` + `cn-mobile-error-ux`

Survive kill via outbox+draft; resume flush; pending≠confirmed; dead-letter per item.

**Decision | Solves | Worsens | Change when…** — Outbox vs read-cache; Direct API vs later BFF; manual conflict vs LWW.

**Skills composed:** scoping, ux-budget, navigation, screen-composition, client-state, remote-state, networking, offline-sync, app-lifecycle, error-ux.

## Turn 2 — silent dual-device loss + kill mid-save

**Breaks first:** wall-clock LWW + non-durable draft.

**Change:** baseRev optimistic concurrency → conflict UX (keep local/remote/copy); debounce flush draft to disk; in_flight → queued with clientRequestId. Do not invent CRDT yet.

## Turn 3 — realtime collaborative cursors

**Reverse:** single-writer outbox-as-enough for that note family.  
**Keep:** outbox for airplane edits on non-collab notes; pending≠confirmed.  
CRDT only with product force — not free day-one.

**Weakest point:** dual-device long offline on same body → conflict UX trust.
