---
name: cn-ai-dev-design
description: >
  This skill should be used when the user asks for AI-driven engineering workflow:
  iterate a feature, refactor safely, research a tech/article, bootstrap a repo,
  align docs to existing code, high-autonomy impl loops, decision/ADR hygiene, or
  "let the agent run most of the change with sparse human gates". Drive by composing
  cn-ai-dev-* blocks — not product JTBD, system architecture encyclopedias, or CI
  platform design. Use whenever this concern is active, even if they do not name
  `cn-ai-dev-design`.
---

# AI-dev engineering (orchestrator)

Drive **AI-assisted engineering changes** by composing `cn-ai-dev-*` blocks.
Output is a **change plan + autonomy contract + (optional) execution evidence**,
not a product framing doc and not a distributed-system design.

## First action

Load this skill fully, then drive `../../../../meta/REASONING-LOOP.md` and
`../../../../meta/DESIGN-CONTRACT.md`. Invoke building blocks by name; do not
paraphrase from memory. Prefer **两遍 Compose**; never silently flip settled
decisions. **残壳 settled** → A restore / B greenfield.

## Routing

Typical early sequence:

1. `cn-ai-dev-change-router` — classify change type + recipe + human-gate density
2. `cn-ai-dev-project-context` — **读点 R0**：load Constitution / Map / Status（缺则最小补壳）
3. `cn-ai-dev-autonomy-contract` — continue/stop、写点 A/B/C、**读点 R0–R5**
4. Branch by type:
   - **research** → `cn-ai-dev-research` （必要时再转立项）
   - **align docs** / 漂移红 → `cn-ai-dev-brownfield-align`（**读点 R1**）+ 必要时 `cn-ai-dev-decision-docs`
   - **greenfield** → `cn-ai-dev-bootstrap`；产品范围不明则 **唤起** `cn-product-design`
   - **iterate / hotfix** → `cn-ai-dev-impl-spec`（多能力先 Phase-0 map；约束桥≠PRD）→ `cn-ai-dev-task-slice` → `cn-ai-dev-impl-loop`（**R2** 按 Map 收口）
   - **refactor** → `cn-ai-dev-refactor-wave` （行为锁）再进 slice/loop
5. Always before "done/built": `cn-ai-dev-verification`（**R3** → 写点 A）
6. Before merge-ready claim: `cn-ai-dev-code-review`（**R4** → 写点 B）
7. Hard decisions / architecture flips: `cn-ai-dev-decision-docs`；触达架构热点则 **链接** 对应 `cn-*-design`
8. Ship/prod gates: **链接** `cn-delivery-design` / `cn-delivery-ci-gates` — 本 pack 只定本地 DoD 与人闸
9. `cn-ai-dev-flow-diagram` when the change map settles

## Guardrails

- **Disk artifacts are progress**; chat alone is not a handoff.
- **Author does not self-grade**; verification + independent review before continue.
- **Plan ≠ evidence**; unrun checks = `UNVERIFIABLE`, never pretend green.
- **Reversible default-autonomous; irreversible needs confirm** (`cn-ai-dev-autonomy-contract`).
- **Lean context**: Constitution / Map / Status / History; **应用端 Client** + BE；**Surface≠route**; **one contract SoT**; code-first; **读点 R0–R5** + **写点 A/B/C**（见 autonomy-contract）— no file-tree tourism. Never impl without R0.
- **Product JTBD / MVP cut** → invoke `cn-product-*`, do not reinvent here.
- **System architecture deep-write** → link `cn-frontend|mobile|backend|agent-design`.
- **CI/CD topology, canary, IaC** → link `cn-delivery-*`.
- Prefer cheapest recipe that meets gates — except Settled 守恒.
- Score weakest dimension before wrap-up; prefer Clarify/Quantify tensions
  (autonomy vs irreversible risk, speed vs evidence).

## Answer contract

Family Required chapters apply. AI-dev-specific minimum:

1. Clarify — change type + named OOS + MVP slices (2–4) + journey of the change
   (intent→built→reviewed) with empty/error/deny (or N/A).
2. Quantify — autonomy budget table: human-gate count, retry cap, evidence level,
   blast-radius class, irreversible actions list (units + 初值待测 where needed).
3. Compose — skill-tagged: router recipe, context roles used, autonomy contract,
   and type-specific blocks (research brief / impl-spec / refactor wave / …).
4. Decision table · Stress · Pivot · Weakest · Skills composed · Heading provenance.
5. Settled patch → Decision delta.

### Heading provenance

| Heading | Tag |
|---------|-----|
| Clarify — 变更类型与范围 | `cn-ai-dev-change-router` |
| Quantify — 自治预算 / 人闸 | `cn-ai-dev-autonomy-contract` |
| 项目上下文 | `cn-ai-dev-project-context` |
| 决策文档 / ADR | `cn-ai-dev-decision-docs` |
| 调研简报 | `cn-ai-dev-research` |
| 实现规格 | `cn-ai-dev-impl-spec` |
| 棕地对齐 | `cn-ai-dev-brownfield-align` |
| 任务切片 | `cn-ai-dev-task-slice` |
| 实现环 | `cn-ai-dev-impl-loop` |
| 验证 / DoD | `cn-ai-dev-verification` |
| 代码审阅 | `cn-ai-dev-code-review` |
| 重构波次 | `cn-ai-dev-refactor-wave` |
| 新仓骨架 | `cn-ai-dev-bootstrap` |
| Stress / Pivot / Trade-offs / Weakest / delta | `cn-ai-dev-design` |

## Building-blocks index

| When… | Use |
|-------|-----|
| What kind of change / which recipe | `cn-ai-dev-change-router` |
| AGENTS / CONSTRAINTS / Map | `cn-ai-dev-project-context` |
| ADR / decision ladder | `cn-ai-dev-decision-docs` |
| How far AI may run alone | `cn-ai-dev-autonomy-contract` |
| Implementation AC | `cn-ai-dev-impl-spec` |
| Research / spike | `cn-ai-dev-research` |
| Docs vs code drift | `cn-ai-dev-brownfield-align` |
| Task breakdown | `cn-ai-dev-task-slice` |
| Coding loop | `cn-ai-dev-impl-loop` |
| Evidence / DoD | `cn-ai-dev-verification` |
| PR review | `cn-ai-dev-code-review` |
| Safe refactor | `cn-ai-dev-refactor-wave` |
| New repo | `cn-ai-dev-bootstrap` |
| Diagram | `cn-ai-dev-flow-diagram` |
