# Fixtures

| Dir | Expect |
|-----|--------|
| `good-600519/` | check-artifacts + check-sources `--all` → exit 0 |
| `trap-blacklist/` | blacklist hit → exit 1 |
| `trap-low-only/` | require-high → exit 1 |
| `trap-cite-sync/` | cite-sync → exit 1 |

Run: `python3 scripts/smoke_fixtures.py`
