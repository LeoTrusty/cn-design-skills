# cn-mobile-runtime-perf — provider: generic

| Knob | Starter | Notes |
|------|---------|-------|
| First lever | Colocate state / stage+defer init | Before memo theater |
| Cold TTID | Inventory pre-frame work; cut sync IO / init tax | Splash ≠ real work |
| Cold TTFD | Defer non-critical SDKs after first frame | Don't defer crash reporter |
| Fully drawn signal | When critical journey usable | Too early collapses TTID≈TTFD |
| Lists | Paginate then virtualize | Don't virtualize tiny lists |
| Images | Size-aware decode + memory/disk caps | Pair ux-budget RSS |
| Measure | Mid-tier **cold** + field | Warm-lab / flagship lies |
| Stack mapping | Open `android` / `ios` / `rn` / `flutter` / `kmp` | Levers differ; don't cross-paste |
