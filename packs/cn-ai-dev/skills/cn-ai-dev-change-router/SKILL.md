---
name: cn-ai-dev-change-router
description: >
  Classify an AI-engineering request into a change type (iterate, refactor,
  research, greenfield, brownfield-align, hotfix, docs/ADR-only, dependency bump)
  and pick the default recipe + human-gate density. Use when starting cn-ai-dev
  work or when the user mixes multiple intents.
---

# Change router

Pick **one primary change type** before coding. Mixed intents → sequence types,
do not fuse into one unbounded run.

## When

- User gives rough intent ("加个优惠券", "调研一下这篇文章能不能用", "重构一下这块")
- Orchestrator needs a recipe + stop points
- Ambiguous whether this is product framing vs engineering change

## Change types (default)

**公共前缀（凡要动代码 / 宣称 built）**：`project-context`（**R0**）→ `autonomy-contract`。下表从类型特有步骤起写；**不得**跳过前缀（docs-adr / 纯 research 停在简报除外——research 仍建议薄 R0）。

| Type | Intent | Default recipe (after prefix) | Human-gate density |
|------|--------|-------------------------------|--------------------|
| **iterate** | Add/change behavior in existing system | impl-spec → slice → loop → verify → review → decision rewrite if needed | Low–medium: confirm AC if ambiguous; always confirm irreversible |
| **hotfix** | Stop bleeding in prod/near-prod | **narrow** impl-spec → tiny slice → **impl-loop**（最小 isolate+RED 若可；禁顺手重构）→ verify → review | Medium: blast-radius confirm; prod ship → delivery + human |
| **refactor** | Structure change, behavior locked | refactor-wave (behavior lock) → slice → loop → verify → review → decision if hard-to-reverse | Medium: approve wave plan; no scope creep |
| **research** | Status quo / tech / article feasibility | research → (optional) decision-docs → stop or hand to iterate/product | Low until "promote to build" |
| **brownfield-align** | Docs/specs must match existing code | brownfield-align → decision-docs / impl-spec refresh | Low; inventing greenfield PRD = fail |
| **greenfield** | New repo / new vertical slice from near-zero | bootstrap → (product if scope fuzzy) → impl-spec → … | Medium: product/MVP confirm if value unclear |
| **docs-adr** | Decision or map only | decision-docs / project-context; skip impl-loop | Low |
| **dep-bump / security** | Upgrade or patch deps | tiny slice → loop（compat RED）→ verify → review; link delivery if release | Medium if public API / data migration |

If product "做不做 / MVP 切什么" is still open → **stop and invoke `cn-product-design`**
(or require an existing handoff). Do not fake product framing inside this router.

**Phase 0（多能力）**：iterate/greenfield 若一条请求含多个可独立验收模块 → recipe 在 `impl-spec` 前标注 **capability-map gate**（见该 skill）；勿与 Map `flow-id` 混为一谈。

## Options

| Option | Use when | Avoid when |
|--------|----------|------------|
| **Single-type run** (default) | One clear verb | User listed research + rewrite + ship as one breath |
| **Sequenced types** | e.g. research → iterate | Treating sequence as parallel unbounded agents |
| **Proposal-only stop** | User wants plan, not code | Claiming "done" without saying proposal-only |
| **Proposal→ship continue** | Explicit high autonomy | Irreversible prod actions without confirm |

## Required output

1. **Primary type** + secondary (if any) with order  
2. **Named OOS** for this run (≥3 or explicit YAGNI) — e.g. "no architecture redesign", "no dep major bump"  
3. **Recipe skill list** (ordered) — each step as **Receives / Owns / Produces**（路由描述后续，不假装已做功）  
4. **Surface split** — 一 surface / 一 owner；缺装 skill 标 **gap**，不代答域百科  
5. **Human-gate checklist** preview (filled in detail by autonomy-contract)  
6. **Escalation triggers** → which other pack to link (`cn-product-*`, `cn-*-design`, `cn-delivery-*`)

**路由 ≠ 做功**：未点名 Inspect/Change/Verify 时只交路由；需要继续执行由编排器显式进入下一步。

## Decision shape

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Type = iterate not refactor | Ships behavior fast | Leaves debt | Same files touched 3× for structure-only pain |
| Type = research first | Avoids wrong build | Delays code | Feasibility already proven in-repo |
| Stop after proposal | Cheap alignment | No shipped value | User said continue / full pipeline |

## Anti-patterns

- Starting to code before type is named  
- "顺便重构" inside hotfix/iterate without flipping type  
- Using research run to silently rewrite production  
- Greenfield bootstrap while beachhead MVP unknown — skip product  
- Filing CI/canary design here instead of linking delivery  

## Distill notes (sources → keep)

- ECC orch / plan staging; Boss stage vs pipeline; BMAD fast lane vs full depth;
  agent-skills DEFINE→…→SHIP; rstack Isolate→Ship — **KEEP** type→recipe idea.  
- **REJECT** nine-persona branding, Greptile-required ship, ECC product runtime.
