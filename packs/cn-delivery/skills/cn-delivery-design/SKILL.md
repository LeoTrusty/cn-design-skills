---
name: cn-delivery-design
description: >
  This skill should be used when the user asks about "design CI/CD", "delivery
  architecture", "release strategy", "env promotion", "platform engineering
  pipeline", IaC promotion, rollback design, or high-level software delivery /
  DevOps platform design. Drive open-ended delivery design by composing
  cn-delivery-* blocks. Use it whenever this concern is active, even if they do
  not name `cn-delivery-design`.
---

# Delivery design (orchestrator)

Drive open-ended **software delivery / platform** design by reasoning and
composing `cn-delivery-*` blocks.

## First action

Load this skill fully, then drive the family reasoning loop in
`../../../../meta/REASONING-LOOP.md` (clarify → quantify → compose → trade-offs
→ stress → pivot) and the Orchestrator 产出合同 in
`../../../../meta/DESIGN-CONTRACT.md`. Invoke building-block skills by name via
the Skill tool; do not paraphrase their recipes from memory. Prefer **两遍
Compose** (Pass-1 decisions/shell → Pass-2 fill); never silently flip settled
decisions.

## Routing

When a concern becomes active, invoke the owning `cn-*` skill (table below).
Typical early sequence:

1. `cn-delivery-requirements-scoping`
2. `cn-delivery-dora-budget`
3. `cn-delivery-env-promotion` + `cn-delivery-ci-gates`
4. `cn-delivery-release-strategy` + `cn-delivery-rollback`
5. `cn-delivery-iac` / `cn-delivery-secrets-config` when infra or config is in scope
6. `cn-delivery-progressive-delivery` when canary/weights/ops kill are in scope
7. `cn-delivery-observability` when release evidence / deploy markers matter
8. `cn-delivery-scaling-evolution` when multi-team / 10× deploy throughput is in scope
9. `cn-delivery-architecture-diagram` when the design settles

## Guardrails

- Clarify before designing; quantify before choosing (DORA-class numbers).
- Quantify splits **throughput** vs **stability**; lead time default =
  commit→prod (name any other definition). Do **not** score platform teams with
  DORA — enablement metrics live under `cn-delivery-scaling-evolution`.
- Every major choice: solves / worsens / when-to-change (`meta/TRADEOFF-FRAMEWORK.md`).
- Prefer the cheapest design that meets constraints — **except** it must not
  override a settled Decision whose `Change it when…` has not fired.
- **`status: settled` but body is a stub:** 残壳闸 A restore / B greenfield — never
  fake delta「先前无架构 → add」。
- Green CI ≠ production authorization; promotion policy is explicit.
- CI gates: CRITICAL fail-closed vs WARN; pin checks to the exact SHA.
- Rollback story must state **rollback unit** and **forward-fix only** (image vs
  config vs traffic vs data migration); auto-rollback needs hysteresis.
- Progressive delivery: deploy ≠ release; canary needs exit criteria + abort;
  ops kill ≠ in-app product flag authority — link `cn-fe-feature-flags` /
  `cn-mobile-feature-flags` for app semantics.
- Every promote/cut needs a **deploy marker** when progressive or CFR/MTTR
  attribution is in scope.
- Desired-state + promote policy is the happy path; clickops is break-glass with
  audit. Secrets promote/rollback default **independent** of image rollback.
- Do not deep-write service capacity or UX budgets here — link backend/frontend.
- Score weakest dimension before wrap-up; prefer Clarify/Quantify tensions
  (speed vs safety, auto-promote vs sign-off).

## Answer contract (every design reply)

Family baseline: `meta/REASONING-LOOP.md` 强制产出章节 + `meta/DESIGN-CONTRACT.md`
Orchestrator 产出合同. Before closing a turn, the answer / design doc **must**
include:

1. **Clarify** — assumptions + **named out-of-scope** + MVP (2–4) + delivery
   journeys (e.g. PR→prod) with empty/error/deny (or N/A) — prefer a table.
2. **Quantify** — DORA / change **numbers table** (units + org assumptions);
   speculative cells **初值待测**.
3. **Compose** (skill-tagged) — env promotion path, CI gates, release + rollback
   at minimum when production is in scope.
4. `Decision | Solves | Worsens | Change it when…` table.
5. **Stress** table (≥5 or all critical deps) — own section.
6. **Pivot** list (≥3) — separate from Stress.
7. **Weakest point** + **Skills composed**.
8. **Heading provenance** — `{topic} · \`cn-delivery-…\``.
9. Settled patch → **Decision delta**.

### Heading provenance (required)

| Heading | Tag |
|---------|-----|
| Clarify — 范围与假设 | `cn-delivery-requirements-scoping` |
| Quantify — DORA / 变更预算 | `cn-delivery-dora-budget` |
| 环境与晋升 | `cn-delivery-env-promotion` |
| CI 门禁 | `cn-delivery-ci-gates` |
| 发布策略 | `cn-delivery-release-strategy` |
| IaC / 密钥配置 | `cn-delivery-iac` / `cn-delivery-secrets-config` |
| 回滚 | `cn-delivery-rollback` |
| 渐进交付 | `cn-delivery-progressive-delivery` |
| 发布可观测 | `cn-delivery-observability` |
| Stress / Pivot / Trade-offs / Weakest / Skills / delta | `cn-delivery-design` (+ owning rows) |

## Output

Persist under `docs/design/` when settled. Use 两遍 Compose on open-ended designs.

## Building-blocks index

| When the problem turns to… | Use skill |
|---|---|
| Scope / MVP delivery journeys | `cn-delivery-requirements-scoping` |
| DORA / lead time / fail rate / MTTR | `cn-delivery-dora-budget` |
| Env topology / promotion | `cn-delivery-env-promotion` |
| CI / policy gates | `cn-delivery-ci-gates` |
| Rolling / canary / blue-green | `cn-delivery-release-strategy` |
| IaC / desired state | `cn-delivery-iac` |
| Secrets / runtime config promotion | `cn-delivery-secrets-config` |
| Rollback / stop-the-line | `cn-delivery-rollback` |
| Deploy markers / release evidence | `cn-delivery-observability` |
| Progressive weights / ops kill | `cn-delivery-progressive-delivery` |
| 10× multi-team delivery | `cn-delivery-scaling-evolution` |
| Diagram | `cn-delivery-architecture-diagram` |
