# Local / IDE — observability & evals

## Defaults

- Local trajectory export (JSONL) for repro; optional opt-in upload.
- Fixture workspaces for golden tasks (small repos / files).
- Assert file diffs, test exits, or structured command results.
- Privacy-first: default local-only logs; clear retention UI.
- Smoke eval before upgrading agent versions.

## Stress notes

- User machine variance → pin tool versions in fixtures where possible.
- Don't ship telemetry that reads unrelated disk without consent.
