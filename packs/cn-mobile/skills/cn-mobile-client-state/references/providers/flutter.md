# cn-mobile-client-state — provider: flutter

Flutter mapping only. Do **not** change generic defaults from Riverpod/Bloc fashion alone.

## Ladder → APIs

| Generic rung | Typical Flutter mapping |
|--------------|------------------------|
| Local widget | `StatefulWidget` + `setState` / `ValueNotifier` |
| Lifted parent | Parent holds notifier; children listen |
| Route / deep-link args | `go_router` / `Navigator` path+query params (ids) |
| Scoped feature store | Riverpod `Notifier` / Bloc scoped to feature |
| App-wide ephemeral | Riverpod / Bloc for rare cross-feature chrome |
| Persisted prefs | `shared_preferences` / `flutter_secure_storage` for prefs only |

## Cubit / Bloc / Riverpod hygiene

| Need | Lean toward |
|------|-------------|
| UI chrome, selectedId, sheet open, draft text | Cubit / Notifier / local |
| GET entities, lists, SWR freshness | Repository + cache (`cn-mobile-remote-state`) — **not** Cubit as SoT |

Do **not** put remote entity lists in Cubit "so everyone can read them". Store
ids; read entities from the remote cache / repository.

## High-churn

Pointer/drag coordinates: prefer listeners + direct paint when you do not need
rebuild every event. Global providers amplify rebuild cost.

## Fork reminder

Strip Riverpod/Bloc/`setState` names — ownership ladder in `SKILL.md` still decides.
