# offline-notes — baseline (competent, no pack skills)

Competent mobile engineer prior knowledge. No `cn-mobile-*` invocation.

## Turn 1

**Scope:** Personal notes on iOS/Android; write offline; sync when online; two devices possible. Skip realtime collab and attachments for MVP.

**Budgets (rough):** cold start to list ~2–3s on mid phone; typing shouldn’t hitch; list scrolls ok with hundreds of rows.

**Architecture sketch:**
- Local SQLite (or Isar/Realm) as the working copy the UI reads.
- A sync worker pushes dirty rows and pulls changes with a cursor.
- Each write gets a client-generated idempotency id so retries don’t duplicate.
- UI state (selected note, editor focus) stays in the screen/ViewModel — don’t dump every GET into a global store “for convenience.”
- Navigation: list → detail by note id; settings separate.

**Sync:** Queue outbound mutations; on reconnect flush. Conflict: last-write-wins by `updatedAt` for MVP — simple. Show a “syncing…” indicator.

**API:** Something like REST `POST /sync` or separate push/pull. Wrap HTTP in a repository class. Probably don’t need a BFF for notes.

**Failure:** Offline banner; retry sync; if a note fails, show error on that row.

## Turn 2 — silent lost edits + kill mid-save

**Breaks first:** LWW by device clock silently drops the other device’s body; in-memory draft lost on process death.

**Change:**
1. Version/etag per note — if base version mismatches, surface a conflict screen (keep mine / keep theirs) instead of quiet overwrite.
2. Persist draft to SQLite on debounce / background, not only RAM.
3. Keep idempotency ids on the queue so kill mid-upload doesn’t double-create.

Don’t jump to CRDT yet — conflict UI is enough until rates are high.

## Turn 3 — collaborative cursors

That needs a different sync model (presence + OT/CRDT). Keep the outbox/queue for offline single-user edits on non-shared notes; for “shared live note” introduce a collab channel later. Don’t rewrite the whole app to CRDT on day one.

**Trade-offs (informal):** local-first SQLite is snappy but conflict UX is work; LWW is easy but loses data; collab is expensive.
