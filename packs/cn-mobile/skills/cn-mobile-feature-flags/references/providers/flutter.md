# cn-mobile-feature-flags — provider: flutter

Flutter evaluation mapping. Same governance as generic.

## Options → APIs

| Generic option | Typical Flutter mapping |
|----------------|------------------------|
| Release / experiment / kill | Remote Config / vendor SDK / custom bootstrap |
| Server bootstrap + cache | HTTP bootstrap → `shared_preferences`/secure store |
| Bundled default + remote | Asset JSON defaults + refresh |
| Store staged rollout | Play / App Store percentage — not a kill switch alone |
| OpenFeature | Dart provider where standardized |
| Removal workflow | Track flags in CI; delete after soak |

## Timing

| Concern | Prefer |
|---------|--------|
| Above-fold | Resolve before first frame, or bundled default without layout swap |
| Offline / SDK down | Per-class fail open/closed — money paths fail closed |
| Store staged | Complements flags; keep in-app kill for fast stop |

## Fork reminder

Strip Remote Config names — owner/expiry/fail class in `SKILL.md` remain.
