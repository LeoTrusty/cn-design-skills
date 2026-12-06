# cn-mobile-runtime-perf — provider: android (native)

Pure Android / Jetpack. Generic TTID/TTFD ladders still own the decision; this
file maps **Android-only** levers.

## Cold-start map

| Generic phase | Android mapping |
|---------------|-----------------|
| Process create | Zygote fork → Application; **ContentProvider** auto-init tax |
| TTID | First Activity frame; framework reports Displayed / TTID |
| TTFD | Call `reportFullyDrawn` when critical journey usable (not at splash) |
| Warm / hot | Process alive vs Activity recreate — still optimize **cold** first |

## Options → APIs

| Generic option | Android mapping |
|----------------|-----------------|
| Collapse multi-init / provider tax | Jetpack **App Startup** — one `InitializationProvider`; lazy `Initializer`s |
| Stage TTID work | Cut sync work in `Application.onCreate` / attachBaseContext; no heavy DB migrate before first frame |
| Defer non-critical init | Post-first-frame / WorkManager; keep crash libs early |
| Shell-first UI | SplashScreen API + cached shell; don't do real work inside splash theme |
| Signal fully drawn | `ComponentActivity.reportFullyDrawn()` after critical content |
| Shrink binary / improve cold | **Baseline Profile** + **Startup Profile** (guided AOT for new installs/updates) |
| Off UI thread | Coroutines / WorkManager; never block main for parse/IO on launch |
| Virtualize lists | `RecyclerView` / LazyColumn; stable keys |

## Measure

| Tool | Use for |
|------|---------|
| `adb shell am start -W` | TotalTime ≈ TTID-ish lab number |
| Perfetto / System Tracing | “Android App Startups” slices |
| Macrobenchmark + Baseline Profile generator | Ship profiles with release |

## 平台特有压力

| Pressure | Design lever |
|----------|--------------|
| Many library ContentProviders | App Startup merge; disable unused auto-init |
| ART without profiles | Ship Baseline/Startup Profiles — don't wait for cloud profiles |
| Mid-tier OEM + thermal | Measure cold on mid-tier; not flagship-only |
| Splash as fake work | Theme splash ≠ Application sync IO |

## Fork reminder

Strip App Startup / Baseline Profile names — TTID/TTFD ladders in `SKILL.md` remain.
When the UI is RN/Flutter hosted on Android, also read `rn.md` / `flutter.md`.
