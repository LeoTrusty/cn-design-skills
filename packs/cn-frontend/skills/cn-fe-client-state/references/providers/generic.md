# cn-fe-client-state — provider: generic

Platform-neutral recipe. Prefer forces and budgets over library names.

## Ownership test (run first)

Ask of every field:

1. Can another actor change the truth while this tab is idle?
2. Is access inherently async?

If **either** is yes → **server state** (hand off). Else → client state; pick a
rung from the SKILL ladder.

## Placement cheatsheet

| Signal | Prefer |
|--------|--------|
| One widget / one screen | Local state |
| Two panels must agree | Lift to common parent |
| Link must reproduce the UI | URL / route state |
| Theme, locale, read-mostly identity | Broadcast channel |
| Command palette, sidebar, multi-feature chrome | Ephemeral client store |
| User toggles that survive reload | Persisted prefs (small) |

## Shape rules (stack-agnostic)

- Group fields that always update together; avoid contradictory parallel flags.
- Do not store what you can derive.
- Prefer IDs + lookup over duplicated objects.
- Prefer flat maps over deep trees when updates touch leaves often.
- Bound lifetime: remount, navigation, session, or explicit persist.

## Anti-patterns

- Global store as the default for every `useState`.
- Caching GET payloads in the client store "for convenience".
- High-frequency input bound to a tree-wide broadcast.
- Persisting large unsaved documents without quota/migration plan.

## Handoffs

- Freshness, invalidation, dedupe → `cn-fe-server-state` / `cn-fe-data-fetching`
- Path/query design → `cn-fe-routing`
- Re-render budgets after placement is correct → `cn-fe-rendering-perf`
