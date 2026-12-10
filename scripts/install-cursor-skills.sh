#!/usr/bin/env bash
# Compatibility wrapper → install-skills.sh (default host: cursor).
set -u
readonly SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec "${SCRIPT_DIR}/install-skills.sh" --host cursor "$@"
