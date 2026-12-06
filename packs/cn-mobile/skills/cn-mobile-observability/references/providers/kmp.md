# cn-mobile-observability — provider: kmp

Shared event schema; crash SDKs usually platform (or multiplatform wrappers).

## Options → APIs

| Generic option | Typical KMP mapping |
|----------------|---------------------|
| Crash + ANR | Platform Crashlytics/Sentry; shared breadcrumb API |
| Release correlation | Shared `AppRelease` (version, build, SHA) |
| Startup / perf field | Shared marks → platform reporters |
| Journey markers | Shared event names + bounded props |
| Breadcrumbs / replay | Shared redaction policy; platform capture |
| Privacy sampling | Shared sampler |

## Symbol upload

| Artifact | Owner |
|----------|-------|
| iOS dSYM / Android R8 map | Each app CI |
| Shared obfuscation maps | common publish pipeline if any |
| Release id | Same `version+build+SHA` from commonMain on both apps |

Without maps, stacks are noise. Redact tokens/PII in shared breadcrumb helpers.

## Fork reminder

Strip Crashlytics/Sentry — measurement options in `SKILL.md` still decide.
