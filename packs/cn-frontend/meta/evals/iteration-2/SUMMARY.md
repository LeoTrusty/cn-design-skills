# Eval iteration 2 — hardened trap + variance pair

Method: same /35 rubric as iteration-1. With-skill arms cite `cn-fe-*` recipes
(including Answer contract). Baseline arms = three kimi-k2.7-code subagents with
**no pack access**. Judge calibrated via existing `judge-controls.json`.

## Scorecard

| Exercise | with-skill | baseline | Δ |
|----------|------------:|---------:|--:|
| `client-vs-server-trap` (hardened Query→Zustand) | **31** | 21 | +10 |
| `admin-dashboard` | **32** | 20 | +12 |
| `microfrontend-trap` | **29** | 18 | +11 |
| **Mean** | **30.7** | **19.7** | **+11.0** |

All three: `block_invocation_real: true` on with-skill; composition ≤1 on baseline
by construction.

## Hardened trap — did difficulty work?

**Partially.** Baseline now **explicitly rejects** `useEffect(() => setOrders(data))`
into Zustand (trap B) — so falsification no longer separates arms the way a weak
model would. Lift remains on:

- Decision tables + weakest-point (Answer contract)
- Ranked breaks-first pivot
- Budget framing
- Skill composition citations

Baseline still wins on raw code density for mutations/URL sync.

## admin-dashboard — where skill helped

- Budgets **before** virtualization; colocate/defer before memo wallpaper.
- Fetch-bound pagination **then** virtualize (virtualize ≠ download 50k).
- KPI island degrade called out as first-class.

Baseline already chose URL filters + independent KPI queries — convergent on
contracts, weaker on clarify/trade-off discipline.

## microfrontend-trap — where skill helped

- Composition-locus vocabulary (build → zones → runtime) and falsifiable
  release-conflict signal.
- Cleaner reverse/keep under 1.2MB + weekly conflicts.
- Turn 3: lazy widget first; remote only if independent deploy is required.

Baseline also rejects day-one MF (strong prior). Turn 2 wording slightly assumes
MF was already in play — with-skill keeps the ladder explicit.

## Backlog (iteration 3)

1. Trap variant that rewards **wrong** mirror (“PM requires Zustand DevTools for
   all server entities”) to stress falsification further.
2. n≥3 runs/arm for stddev (these are n=1 directional).
3. Optional prior-skill regression arm now that Answer contract landed.

Artifacts under each exercise folder + `verdict.json`.
