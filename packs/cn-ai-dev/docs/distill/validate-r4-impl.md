# Validate R4 — P0/P1/P2 实现环

**PACK=cn-ai-dev** · 直接落地

## Sources

- Local: ECC / boss / rstack / agent-skills / BMAD / arcforge
- Web: SERP **642** URLs → `_url_clean_impl_r4.json`

## Claims

| Claim | Verdict | Landing |
|-------|---------|---------|
| AC+verify method+OOS+contract SoT+flow-id bind handoff | ACCEPT | `impl-spec` |
| Vertical slice + write-set + per-task verify | ACCEPT | `task-slice` |
| Isolate + TDD RED/GREEN + R2 + stop conditions | ACCEPT | `impl-loop` |
| Research promote/no-promote; no silent prod rewrite | ACCEPT | `research` |
| Behavior lock; extract one; ban feature smuggle | ACCEPT | `refactor-wave` |
| Lean AGENTS/CONSTRAINTS/Map stub; product first if MVP fuzzy | ACCEPT | `bootstrap` |
| Local DoD → ready-for-PR; link delivery; no merge/prod by default | ACCEPT | `verification` P2 |
| Optional flow-id on product handoff | ACCEPT | `cn-product-handoff` thin |
| Capability constraints bridge (trust/data/states/rollout/failure; fixed\|pref\|open; ready-impl\|needs-arch\|needs-product) | ACCEPT | `impl-spec` deepen（ECC product-capability） |
| Phase-0 capability map when multi-module; ≠ flow-id | ACCEPT | `impl-spec` + `change-router` |
| Assumptions first; AC = intent∧success∧verify; Spec Law thin; Contract Matrix one-liner | ACCEPT | `impl-spec` |
| Full PRD chapters / memlog ticket tree / persona PM / new cn-prd pack | REJECT | — |
| Greptile 5/5 / Boss brand / CI topology / JTBD rewrite | REJECT | — |

## Fork test

Principles hold without Cursor/Claude/Greptile names → OK.

## Formal evals

- `meta/evals/iteration-4` mean_delta **20.8**（/35；4 domains）
- `run_checks.py` OK（cases=7）

