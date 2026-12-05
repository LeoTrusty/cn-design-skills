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

1. More eval variance: second exercise (`admin-dashboard` / `microfrontend-trap`) ≥3× arms
2. Orchestrator answer-contract hardening (Decision table + weakest-point) from iteration-1 backlog
3. `cn-mobile`: deepen `cn-mobile-runtime-perf`, `cn-mobile-offline-sync`, `cn-mobile-navigation` (+ evals)
4. `cn-agent`: deepen tool/memory/permissions blocks (+ evals)
5. Pack release checklist when cutting a release
6. Git commit / tag — only when explicitly requested

## Frontend eval status

- `iteration-1`: `client-vs-server-trap` — with-skill **31/35** vs baseline **19/35** (Δ +12)
- `run_checks.py` green
