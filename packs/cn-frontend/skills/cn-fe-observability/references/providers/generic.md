# cn-fe-observability — provider: generic

| Signal | Minimum | Notes |
|--------|---------|-------|
| Field CWV | LCP/INP/CLS with route label | p75 / % good |
| Errors | type, stack, release, route | private sourcemaps |
| Release id | commit SHA or digest in payload | required for correlation |
| Smoke | health + one auth journey post-deploy | before full traffic |

Privacy: no passwords, tokens, full card numbers, or unbounded free-text PII in events.
