# cn-mobile-ux-budget — provider: kmp

Shared modules affect binary and startup; frame budgets stay platform.

## Measure

| Budget | Typical approach |
|--------|------------------|
| Cold → interactive | Platform lab + shared bootstrap phase marks |
| Frame / scroll | Android Studio / Instruments on UI apps |
| Binary / download | Per-app size; attribute shared module Δ |
| Memory / OOM | Platform profilers; shared cache caps |

## Forced moves (KMP-flavored)

| Miss | Prefer |
|------|--------|
| Cold start | Defer shared SDK init phases; avoid sync IO on main |
| Jank | Keep heavy work on shared background dispatchers; UI virtualization platform |
| Fat binary | Audit commonMain deps; don't pull UI into shared |
| Memory | Shared cache size policies |

Module boundary: shared domain modules vs platform UI apps — size regressions
often come from accidental shared dependency growth.

## Fork reminder

Strip dispatcher/module names — journey budgets in `SKILL.md` remain.
