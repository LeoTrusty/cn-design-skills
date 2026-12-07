# Determinism — generic

| Claim type | Prefer veto |
|------------|-------------|
| File exists / non-empty | script |
| Placeholders / template tokens in prose | script (strip fences first) |
| Section shape / summary-first | script |
| GWT / unique verdict line | script |
| Path policy | hook or pre-Write script |
| Design quality / traceability | verifier LLM / human |
| Release | human / delivery link |

Exit codes: 0 pass · 1 check fail · 2 usage.  
Checker never grades semantics; verifier never replaces existence checks.
