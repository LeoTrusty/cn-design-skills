---
name: cn-ai-dev-impl-spec
description: >
  Write implementation-level acceptance criteria, named in/out of scope, contract
  touchpoints, capability constraints, and verification methods. Consume
  cn-product-handoff / Gherkin and Map flow-ids when present — do not reinvent
  product JTBD. Use before task-slice; Phase-0 capability map when multi-module.
---

# Implementation spec

**What/why from product; how-to-verify + hidden engineering constraints here.**  
Spec before (or tightly with) code. This is **not** a PRD.

## When

- Change type iterate / hotfix / greenfield after R0  
- Handoff or Gherkin exists — **review & bind**, do not rediscover JTBD  
- Need AC before `cn-ai-dev-task-slice`  
- Product intent clear but trust / data / lifecycle / rollout still implicit  

## Consume product / Map

| Input | Use |
|-------|-----|
| `cn-product-handoff` locked decisions + OOS + journeys | Copy; mark altitude what/why |
| Built-in Gherkin Features | Bind scenarios → AC / surface ids |
| Map `flow-id` | Required link on every AC cluster |
| Missing handoff + fuzzy value | Stop → `cn-product-design` |

## Phase 0 — Capability map（仅多能力时）

当**一条请求**绑了多个可独立验收的能力（各自消费者/数据、可单独砍掉）时，**先于写 AC**：

```text
| module-id | responsibility | depends-on |
| identity  | …              | —          |
Build order: …
```

- Stable **kebab-case** module ids；中途不改名  
- 依赖单向、无环；契约写在 **provider** 模块的 touchpoints  
- ≠ Map `flow-id`（旅程/表面）；这是能力拆分  
- 人审地图 → 再按序为各模块写本 skill 字段  

单能力请求：**跳过** Phase 0。

## Before writing — Assumptions

列 **ASSUMPTIONS**（平台、鉴权、存储、兼容范围…）；请人纠正或记入 Open questions。  
禁止默填模糊需求。模糊动词先 **reframe 成可测 success**（例：「更快」→ LCP/延迟阈值）再写 AC。

## Required fields

1. **Capability restatement** — who · new capability · outcome change（一句）  
2. **Goal** (solution-light) + **flow-id(s)** + surfaces（Map 或拟定）  
3. **In scope** / **Out of scope**（named；silence ≠ OOS；V2 一行：what + why deferred）  
4. **AC**（3–7）：每条 = **intent（WHAT）+ success（可观测）+ verification method**  
5. **Capability constraints**（缺省写「N/A + why」）  
   - business rules / invariants  
   - trust boundaries · data ownership  
   - states & transitions  
   - rollout / migration  
   - failure & recovery  
   标注每条：**fixed policy** | **arch preference** | **open**  
6. **Always / Ask-first / Never**  
7. **Contract touchpoints** — **one** machine-checkable SoT；可选 **Contract Matrix** 行：`SoT ↔ test/evidence id`  
8. **Open questions** — owner + blocking?  
9. **Evidence class**（见 `cn-ai-dev-verification`）  
10. **Handoff gate** — `ready-impl` | `needs-arch`（→ `cn-*-design`）| `needs-product`（→ `cn-product-*`）  

**Spec Law（薄）**：Constraint 必须能弯设计，否则删；需求 id/flow-id **不复用、不重排**；冲突摊开两边，禁止静默择一；load-bearing 才进正文。

**Stop**：写出后摘要 + Open questions → **等人批准本轮再进** `task-slice`（高自治续跑除外，仍须 gate 记录）。

## Options

| Option | Use when | Avoid when |
|--------|----------|------------|
| **Handoff-bound** (default) | Product framing exists | Rewriting MVP essay |
| **Spec-from-code align** | Brownfield; docs lag | Inventing greenfield PRD |
| **Spike-bound** | After research promote | Treating spike notes as AC |
| **Multi-module** (Phase 0) | Independently shippable capabilities | Single AC cluster |

## Decision shape

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Bind flow-id before slice | Traceability | Extra field | Pure docs-adr change |
| Contract SoT link only | No dual catalogs | Thin for readers | Onboarding needs ADR why |
| Phase-0 map first | Cheap boundary review | Ceremony | Truly one capability |
| needs-arch / needs-product stop | Avoid mid-PR rediscovery | Latency | Constraints already settled |

## Anti-patterns

- Replacing product handoff with a new PRD / 竞品·画像百科  
- AC without success signal or verification method  
- Wiki + mock + code as three “contracts”  
- Deleting OOS so the build doc “looks clean”  
- Inventing regulated thresholds or product picks on open questions  
- Skipping Phase 0 then writing one mega-spec for four modules  

## Distill notes

- ECC `product-capability`（PRD→SRS 约束桥）— KEEP；REJECT 新 PRD pack  
- agent-skills Phase-0 map / assumptions / success reframe / stop-after-spec — KEEP  
- BMAD Spec Law（intent∧success、稳定 id、冲突仲裁）— KEEP 原则；REJECT memlog/票务树/人设  
- boss Contract Matrix — KEEP 一行；REJECT 大章 PRD  
