# cn-design-skills — scaffold status

> **Status:** Directory scaffold `0.1.0` created beside `system-design-skills`.
> Building-block bodies filled via `meta/skill-distill` and real project needs
> (frontend complete; agent distilled 2026-12; mobile still open; backend migrated 2026-12;
> delivery scaffold 2026-12; product scaffold 2026-12).

## Done

- Family `meta/` (contract, loop, trade-offs, ownership, naming, distill)
- Eight installable packs: `cn-frontend` / `cn-mobile` / `cn-agent` / `cn-backend` / `cn-delivery` / `cn-product` / `cn-ai-dev` / `cn-skillware`（delivery/product/skillware=scaffold；ai-dev=R1–R6）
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

## Done (ai-dev R1–R6 2026-12)

- `packs/cn-ai-dev` scaffold + R1–R6：anti-drift + P0–P2 + R5 leftover + R6 LoopForge 纠偏（三事实/`WAITING`）
- Skills: router/context/decision/autonomy + brownfield/verify/review + impl-spec/slice/loop + research/refactor/bootstrap
- Overlay + OWNERSHIP; evals iteration-1…5（iteration-5 mean_delta≈22.3）
- Thin product handoff `flow-id` → ai-dev Map/impl-spec

## Done (skillware scaffold 2026-12)

- `packs/cn-skillware` domain pack: orchestrator `cn-skillware-design` + `cn-sw-*` blocks
- Config三分 / agents-not-default / not skill-creator main path locked in ownership + overlay
- Evals traps + `docs/design/boss-pipeline-smoke.md`; `run_checks.py`

## Done (skillware R1-P0 distill 2026-12)

- Deepened `cn-sw-determinism-boundary` / `config-overlay` / `artifact-truth` / `runtime-surface` (+ deep-dives)
- Validate log: `packs/cn-skillware/docs/distill/validate-r1-p0.md`
- Corpus: boss checker, BMAD customize/三分, rstack evidence spirit, ECC hooks posture

## Done (skillware R1-P1 distill 2026-12)

- Deepened `cn-sw-orchestration` / `verification-stack` / `packaging-release` / `host-adapter` / `authority-review`
- Validate log: `packs/cn-skillware/docs/distill/validate-r1-p1.md`
- Corpus: boss continuation-chain; agent-skills Tier1–3; setup-after-update; host gap matrix; no-self-grade

## Still open

1. `cn-mobile`: deepen `cn-mobile-runtime-perf`, `cn-mobile-offline-sync`, `cn-mobile-navigation` (+ evals)
2. `cn-backend`: optional distill deepen for CN/self-hosted providers; smoke evals under new names
3. `cn-delivery`: deepen building-block bodies via `cn-skill-distill`; add providers (GHA/GitLab/Argo/TF…) + smoke evals
4. `cn-product`: deepen thin framing bodies via `cn-skill-distill`; smoke handoff → `cn-frontend-design` eval
5. `cn-ai-dev`: R1–R6 + iteration-5 scored；可选 n≥3 方差或真机对话冒烟
6. `cn-skillware`: R1-P0/P1/P2 + evals i2/i3/i4 (i4 P2 progressive/routing Δ≈26.7); next optional i4 n≥3 or commit
7. Pack release checklist when cutting a release
8. Git commit / tag — only when explicitly requested
