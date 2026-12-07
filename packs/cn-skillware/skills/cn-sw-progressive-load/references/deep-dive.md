# Progressive load — deep dive

## Budget heuristics (defaults, not religion)

| Artifact | Soft cap | Action over cap |
|----------|----------|-----------------|
| Entry `SKILL.md` | ~500 lines | Push to `references/`; keep index |
| Supporting reference | ~100 lines if rarely needed | Split by phase/topic |
| Inline code in SKILL | Prefer 0 large blocks | Move to `scripts/` |

Tune numbers to host context; keep **a** number in the design doc.

## Phase→refs map template

| Phase / command | Required refs | Optional depth |
|-----------------|---------------|----------------|
| setup | `references/setup.md` | — |
| stage-prd | `references/prd-contract.md` | `references/prd-examples.md` |
| verify | `references/verify.md` | — |

Orchestration decides **when** the phase is current; this map decides **what files** open.

## One-level rule

`SKILL.md` → `references/foo.md` is OK.  
`references/foo.md` → "see bar.md for the real rules" as the only content is **not** —
inline the rule or make `bar` a first-class table entry from SKILL.
