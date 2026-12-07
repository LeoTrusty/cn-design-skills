# cn-design-skills — scaffold status

> **Status:** Directory scaffold `0.1.0` created beside `system-design-skills`.
> Building-block bodies filled via `meta/skill-distill` and real project needs
> (frontend complete; agent distilled 2026-12; mobile still open; backend migrated 2026-12;
> delivery scaffold 2026-12; product scaffold 2026-12).

## Done

- Family `meta/` (contract, loop, trade-offs, ownership, naming, distill)
- Seven installable packs: `cn-frontend` / `cn-mobile` / `cn-agent` / `cn-backend` / `cn-delivery` / `cn-product` / `cn-ai-dev`（delivery/product=scaffold；ai-dev=R1 distill）
- Plugin manifests (Agent Plugins + Claude + Codex marketplace stubs)
- Orchestrators, commands, agents, Cursor distill adapters
- Providers: fe=`generic+react`; mobile=`generic+rn+flutter+kmp`; agent=`generic+server+local`; backend=`generic+aws+azure+gcp` (+ Temporal where present)

## Done (frontend authorship)

- `cn-frontend` building-block bodies filled via skill-distill (2026-12)
- `packs/cn-frontend/meta/evals/` authored: `evals.json`, expanded `trigger-evals.json`, `judge-controls.json`, README
- Building blocks filled; **3 deepen distill rounds** logged in `packs/cn-frontend/meta/evals/distill-rounds-2026-12.md`
- Orchestrator **Answer contract** landed
- `iteration-1`: trap — **31** vs **19** (Δ +12)
- `iteration-2`: hardened trap / admin / mfe — mean **30.7** vs **19.7** (Δ +11)
- `run_checks.py` green

## Done (agent authorship)

- `cn-agent` building-block bodies filled via skill-distill (2026-12): tool / memory /
  permissions / orchestration / observability / runtime-cost / requirements /
  scaling / architecture-diagram + providers (`generic`/`server`/`local`)
- Orchestrator **Answer contract** + `docs/GUIDE.md` failure signals
- `packs/cn-agent/meta/evals/` authored: `evals.json` (4 exercises), `trigger-evals.json`,
  `judge-controls.json`, `run_checks.py`
- `iteration-1` on `mcp-trust-trap`: **33** vs **20** (Δ +13); `run_checks.py` green

## Done (agent iteration-2)

- Variance on `coding-agent-local` / `multi-agent-premature` / `memory-poison-rag`
- mean **33.3** vs **20.7** (Δ **+12.7**); `run_checks.py` includes iteration-2 gate

## Done (agent expand 2026-12)

- New components: `cn-agent-retrieval`, `cn-agent-prompt-channels`, `cn-agent-run-lifecycle`
- Dual-stream owned by run-lifecycle; memory hands off RAG pipeline to retrieval
- `cn-agent-typed-judgment` (+ `providers/jev.md`); deploy deepen on run-lifecycle/permissions server
- Ownership / triggers / GUIDE / design orchestrator updated

## Done (backend migration 2026-12)

- `packs/cn-backend` scaffolded from sibling `system-design-skills`
- All skills renamed to `cn-backend-*` (orchestrator=`cn-backend-design`)
- Command `/design-backend`, agent `cn-backend-orchestrator`, evals + `run_checks.py` ported
- Family README / OWNERSHIP / NAMING updated — distributed concerns owned here

## Done (ai-dev R1–R4 2026-12)

- `packs/cn-ai-dev` scaffold + R1–R4 distill: anti-drift Surfaces/R0–R5 + P0–P2 impl loop
- Skills: router/context/decision/autonomy + brownfield/verify/review + impl-spec/slice/loop + research/refactor/bootstrap
- Overlay + OWNERSHIP; evals iteration-1…4（iteration-4 mean_delta≈20.8）
- Thin product handoff `flow-id` → ai-dev Map/impl-spec

## Still open

1. `cn-mobile`: deepen `cn-mobile-runtime-perf`, `cn-mobile-offline-sync`, `cn-mobile-navigation` (+ evals)
2. `cn-backend`: optional distill deepen for CN/self-hosted providers; smoke evals under new names
3. `cn-delivery`: deepen building-block bodies via `cn-skill-distill`; add providers (GHA/GitLab/Argo/TF…) + smoke evals
4. `cn-product`: deepen thin framing bodies via `cn-skill-distill`; smoke handoff → `cn-frontend-design` eval
5. `cn-ai-dev`: R1–R4 done (anti-drift + impl loop P0–P2); optional deepen providers / more eval variance
6. Pack release checklist when cutting a release
7. Git commit / tag — only when explicitly requested
