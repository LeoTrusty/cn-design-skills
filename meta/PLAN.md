# cn-design-skills — scaffold status

> **Status:** Directory scaffold `0.1.0` created beside `system-design-skills`.
> Building-block bodies are **contract-shaped placeholders**; fill via
> `meta/skill-distill` and real project needs.

## Done

- Family `meta/` (contract, loop, trade-offs, ownership, naming, distill)
- Three installable packs: `cn-frontend` / `cn-mobile` / `cn-agent`
- Plugin manifests (Agent Plugins + Claude + Codex marketplace stubs)
- Orchestrators, commands, agents, Cursor distill adapters
- Providers: fe=`generic+react`; mobile=`generic+rn+flutter+kmp`; agent=`generic+server+local`

## Done (frontend authorship)

- `cn-frontend` building-block bodies filled via skill-distill (2026-12)
- `packs/cn-frontend/meta/evals/` authored: `evals.json`, expanded `trigger-evals.json`, `judge-controls.json`, README

## Still open

1. Eval n≥3 variance / optional prior-skill regression; further trap hardening if needed
2. `cn-mobile`: deepen `cn-mobile-runtime-perf`, `cn-mobile-offline-sync`, `cn-mobile-navigation` (+ evals)
3. `cn-agent`: deepen tool/memory/permissions blocks (+ evals)
4. Pack release checklist when cutting a release
5. Git commit / tag — only when explicitly requested

## Frontend status

- Building blocks filled; **3 deepen distill rounds** logged in `packs/cn-frontend/meta/evals/distill-rounds-2026-12.md`
- Orchestrator **Answer contract** landed (iteration-1 backlog)
- `iteration-1`: trap — **31** vs **19** (Δ +12)
- `iteration-2`: hardened trap / admin / mfe — mean **30.7** vs **19.7** (Δ +11)
- `run_checks.py` green
