# cn-mobile-observability — provider: flutter

Crashlytics/Sentry Flutter plugins; stamp every release.

## Options → APIs

| Generic option | Typical Flutter mapping |
|----------------|------------------------|
| Crash + ANR | `firebase_crashlytics` / Sentry Flutter |
| Release correlation | `package_info_plus` version+build on every event |
| Startup / perf field | Timeline custom events; Firebase Performance |
| Journey markers | Bounded analytics events |
| Breadcrumbs / replay | Careful; privacy review |
| Privacy sampling | Sample high-volume logs |

## Symbols

| Platform | Need |
|----------|------|
| iOS | dSYM upload |
| Android | Proguard/R8 mapping |
| Dart | Obfuscation map upload when `--obfuscate` |

Wire `FlutterError.onError` / platform dispatchers into the crash SDK.

## Fork reminder

Strip Crashlytics plugin names — alert/owner/release rules in `SKILL.md` remain.
