# Determinism boundary — deep dive

## Checker vs verifier (invariant)

| | Checker | Verifier |
|--|---------|----------|
| Decides | Existence, placeholders, section shape, typed patterns | Testability, trace to requirements, design fitness |
| Tooling | Script / CI job | LLM pass, human, or separate skill |
| When | Every stage advance | After checker green |
| Failure | Exit non-zero; block continuum | Reject quality claim; may request rewrite |

Author of the artifact must not be the sole verifier for high-cost claims.

## Exit codes (recommended)

| Code | Meaning |
|------|---------|
| 0 | All required checks passed |
| 1 | At least one check failed |
| 2 | Usage / path error (not a soft pass) |

## Prose hygiene

Before applying placeholder / GWT / heading rules, strip fenced blocks and inline code so quoted examples do not false-fail.

## Example contract slices (vendor-neutral)

Inspired by production checkers (structure only):

- Markdown: first `##` is Summary/摘要
- No TBD / 待确认 / `{{tokens}}` in prose
- PRD-like: Out-of-scope section + GWT acceptance + priority markers
- Architecture-like: alternatives/trade-off language present
- Review-like: exactly one verdict on the verdict line

Semantic “is this alternative good?” stays with verifier.
