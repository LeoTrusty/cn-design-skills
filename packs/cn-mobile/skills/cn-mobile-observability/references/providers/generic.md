# cn-mobile-observability — provider: generic

| Signal | Minimum | Notes |
|--------|---------|-------|
| Crashes | type, stack, release, device class | private symbols |
| ANR / freeze | rate by release | Android critical |
| Release id | version + build + commit/digest | required for correlation |
| Startup | cold-start ms by journey | field p75 |
| Smoke | crash-free + one auth journey post-rollout | before full % |

Privacy: no passwords, tokens, full card numbers, or unbounded free-text PII.
