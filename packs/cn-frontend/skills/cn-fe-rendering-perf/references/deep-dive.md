# Rendering performance — deep dive

## Interview posture

"Measure, name the bottleneck class, fix that" beats listing memo APIs.

## Common false friends

- Lower render count with worse INP (main thread still blocked).
- `memo` on cheap leaves; unstable props defeat it.
- Virtualizing 20 rows of text.

## EVAL-ONLY

Reciting Virtual DOM diff algorithm without a budget or profile.
