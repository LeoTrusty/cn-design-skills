# cn-mobile-observability — provider: rn

Crash/ANR + release stamps. Symbolicate JS and native.

## Options → APIs

| Generic option | Typical RN mapping |
|----------------|-------------------|
| Crash + ANR | Sentry / Firebase Crashlytics (native + JS) |
| Release-correlated telemetry | Stamp `version` + `buildNumber` / git SHA on SDK |
| Startup / perf field | Custom marks; Sentry performance / Firebase Performance |
| Journey markers | Bounded event names (route templates, not raw ids) |
| Breadcrumbs / replay | Opt-in; redact PII/tokens |
| Privacy sampling | Sample non-fatals; always keep crashes |

## Symbol / map upload

| Artifact | CI action |
|----------|-----------|
| JS source maps | Upload to Sentry/Crashlytics-compatible pipeline |
| iOS dSYM | Upload on archive |
| Android mapping | Proguard/R8 mapping upload |

Without maps, stacks are noise. Keep maps private.

## Fork reminder

Strip Sentry/Crashlytics names — crash-free % and release stamp rules in `SKILL.md` remain.
