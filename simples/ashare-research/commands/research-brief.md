---
description: Run brief stage for an A-share ticker into .research/<ticker>/.
argument-hint: <ticker>
---

Load skill `research-brief` (and index `ashare-research` if needed).

Ticker: **$ARGUMENTS**

1. Ensure setup done (`_research/custom/sources.toml` exists).
2. Follow brief stage reference; write `brief.md` + `sources.yaml`.
3. Run check-artifacts --stage brief and check-sources --all.
4. On green: next_stage --after brief, then **stop** (default stage mode).
