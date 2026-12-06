# cn-mobile-runtime-perf — provider: generic

| Knob | Starter | Notes |
|------|---------|-------|
| First lever | Colocate state / defer init | Before memo theater |
| Lists | Paginate then virtualize | Don't virtualize tiny lists |
| Cold start | Defer non-critical SDKs | Owner per SDK |
| Images | Size-aware decode + caps | Pair memory budget |
| Measure | Mid-tier device + field | Flagship-only lies |
