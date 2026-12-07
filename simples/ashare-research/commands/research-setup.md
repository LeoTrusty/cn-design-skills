---
description: Initialize _research/ install-state and seed/migrate custom source-policy (never wipe .research or custom).
argument-hint: [--root <path>]
---

Run ashare-research setup for the current project.

1. Execute: `python3 <ashare-research-package>/scripts/research_setup.py --root <project-root>`
2. Confirm `_research/config.toml`, `_research/custom/sources.toml`, and `.research/` exist.
3. Remind: after any skills update, re-run this command; never `rm -rf` custom or `.research`.
4. If `$ARGUMENTS` contains a path, pass it as `--root`.
