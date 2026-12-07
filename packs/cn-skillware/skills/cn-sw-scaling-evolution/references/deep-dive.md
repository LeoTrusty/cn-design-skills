# Scaling evolution — deep dive

## Rung inventory checklist

Ask what already ships (yes/no):

| Capability | Implies at least rung |
|------------|----------------------|
| One SKILL + optional scripts | 1 |
| Stage commands + artifact DAG + checker | 2 |
| Catalog / install_groups / Tier2 near-misses | 3 |
| Setup writes install-state; custom survives update | 4 |
| Module roster, profiles, provenance, inert records | 5 |

Aspirational README diagrams do **not** count.

## Anti-patterns

- **Platform cosplay** — folders named `_platform` with no setup/overlay.
- **Catalog without Tier2** — install groups that still silently mis-route.
- **Climb for parity** — copying BMAD/ECC module count without their pain signals.
