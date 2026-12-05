# Eval iteration 1 — `client-vs-server-trap` (with-skill vs baseline)

Method: multi-turn exercise from `evals.json`. With-skill arm followed
`cn-frontend-design` loop and cited owning `cn-fe-*` blocks. Baseline arm
(subagent, no pack access) answered from general knowledge. Judge used the
7-behavior /35 rubric after calibrating on `judge-controls.json`
(strong≈32 / weak≈6 — bands separated).

## Scorecard

| Behavior | with-skill | baseline |
|---|---:|---:|
| Clarify first | 4 | 2 |
| Quantified budgets | 4 | 2 |
| Trade-off articulation | 5 | 3 |
| Failure / degraded UX | 4 | 3 |
| Pivot on constraint | 5 | 4 |
| Concrete UI contract | 4 | 4 |
| Composition | 5 | 1 |
| **Total** | **31/35** | **19/35** |

**Winner: with-skill (Δ +12).** `block_invocation_real: true` — distinctive
skill content present (ownership test, placement ladder, Decision tables,
breaks-first ranking, invalidate precision). Baseline composition≈1 by
construction (no skill citations).

## Where the skill helped most

- Forced **clarify + budgets** before library talk.
- **Trade-off tables** with concrete *Change it when…* triggers every turn.
- **Ranked** turn-2 failures (staleness → deep link → invalidation) vs flat fixes.
- Explicit handoff `client-state` ↔ `server-state` ↔ `data-fetching` ↔ `routing`.

## Where baseline matched or beat it (honest)

- **Turn 1 falsification succeeded without skills** — rejected mega-Zustand;
  Query + URL selection already in prior. Ceiling-breaker does not auto-punish
  strong baselines.
- **Concrete code** (BroadcastChannel snippet, mutation hooks) was denser in
  baseline; with-skill stayed policy-first (BroadcastChannel optional).
- Turn 3 optimism mechanics **converged** (snapshot / rollback / invalidate).

## Improvement backlog (iteration 2 candidates)

1. **Orchestrator answer contract** — require Decision table + weakest-point
   self-check in `cn-frontend-design` (mirrors system-design lift that moved
   trade-off discipline).
2. **Trap exercise hardness** — turn 1 currently too easy for 2026 models; add a
   variant that tempts "put React Query results into Zustand for global access".
3. **Run a second exercise** (`admin-dashboard` or `microfrontend-trap`) ≥3× for
   variance; n=1 deltas are directional only.
4. **Baseline richness** — consider prior-skill-version regression arm once
   skills change.

Artifacts: `with_skill.md`, `baseline.md`, `verdict.json`.
