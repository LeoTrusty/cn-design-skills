#!/usr/bin/env bash
# Claude Stop hook: if ASHARE_CHECK_TICKER is set, refuse stop when checkers are red.
set -euo pipefail
ROOT="${ASHARE_RESEARCH_ROOT:-$(pwd)}"
TICKER="${ASHARE_CHECK_TICKER:-}"
STAGE="${ASHARE_CHECK_STAGE:-brief}"
if [[ -z "$TICKER" ]]; then
  exit 0
fi
SCRIPTS="$ROOT/_research/scripts"
if [[ ! -d "$SCRIPTS" ]]; then
  SCRIPTS="$(cd "$(dirname "$0")/../scripts" && pwd)"
fi
python3 "$SCRIPTS/check_artifacts.py" --root "$ROOT" --ticker "$TICKER" --stage "$STAGE"
python3 "$SCRIPTS/check_sources.py" --root "$ROOT" --ticker "$TICKER" --all
