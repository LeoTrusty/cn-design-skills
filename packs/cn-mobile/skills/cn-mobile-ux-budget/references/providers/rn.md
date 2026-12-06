# cn-mobile-ux-budget — provider: rn

Measurement + module levers for RN budgets. Numbers stay team-tuned in SKILL.

## Measure

| Budget | Typical RN tooling |
|--------|-------------------|
| Cold → interactive | Custom marks around JS init + first screen; Flipper/Perf Monitor |
| Frame / scroll | Perf Monitor / Systrace; FlashList metrics in lab |
| Binary / download | Xcode/Android size reports; Hermes bytecode size |
| Memory / OOM | Xcode Instruments / Android Studio Profiler |

## Forced moves (RN-flavored)

| Miss | Prefer |
|------|--------|
| Cold start | Defer SDKs post-`InteractionManager`; cut bridge sync work |
| List jank | FlatList/FlashList; simplify cells |
| Fat binary | Audit native modules; strip locales; Hermes |
| Memory | Image resize; cache caps |

Module boundary: keep feature screens isolatable so deferral and lazy require
stay local (`cn-mobile-screen-composition`).

## Fork reminder

Strip Flipper/FlashList — gates and levers in `SKILL.md` remain.
