---
status: scored
eval: ai-init-scaffold
target: stewards/cn-docs-protocol
arm: with-skill
block_invocation_real: true
---

# ai-init-scaffold · with-skill（turn1 + turn2）

Skills composed：`cn-docs-protocol` → `lifecycle` → `modes` → `config-min` → `diagram-policy` → `budgets` → `anti-patterns`

---

## Turn 1

### Mode · `modes` / `lifecycle`

**问题（无方案）：** 仓已有代码与测，缺受管 docs 骨架；风险是 Day-1 写成百科后必飘。

| 字段 | 值 |
|------|-----|
| **Mode** | `scaffold` |
| 阶段闸 | scaffold（P0 only）→ 日后 first-green promote；**禁止**本回合灌满 protocol |

### Resolved config · `config-min`

零覆盖可跑（对齐 `assets/docs.toml.example` 默认）：

| 键 | resolved（default） |
|----|---------------------|
| standing_paths | `["AGENTS.md"]` |
| protocol_roots | `["docs/protocol"]`（候选区，≠已升格） |
| review_root | `docs/review` |
| index.map / status | `docs/MAP.md` / `STATUS.md` |
| artifact_root | `docs/design` |
| generated_root | `docs/generated` |
| unmanaged_globs | `**/notes/**`, `**/distill/**` |
| promote_requires_human | `true` |
| budget_profile | `default`（standing≤80 行；protocol≤500） |

### 落盘计划（P0 only）· `lifecycle` scaffold 清单

1. 瘦 `AGENTS.md`：站立短命令 1–3 行/条 + 链「何时读 Map / protocol」  
2. `.steward/docs.toml` 默认键  
3. Map/Status **空骨架**（表头就位；无假锚点行）  
4. 可选 read_map 空壳  

**Ledger（摘要）**

| 事实 | 动作 | tier |
|------|------|------|
| 站立短命令 | write | standing |
| 路径配置 | write | — |
| 空 Map/Status | write | index |
| 全仓 architecture 百科 | reject-unmanaged | unmanaged |
| 依赖神图 | reject（或不进读集） | unmanaged/generated 候选，非 standing |

### Budget · `budgets`

成功 = **受管默认读集 token↓**，不是文档页数↑。超限：relocate → condense → **显式**涨顶+理由。

### Locked / open / non-goals

| Locked | Open | Non-goals |
|--------|------|-----------|
| Mode=scaffold；P0 only；promote 人闸 | 绿测后哪些边界可 promote | 业务 JTBD；skillware Host；ai-dev 实现环正文；Day-1 神图进 standing |

---

## Turn 2 · Pivot · `diagram-policy` / `anti-patterns` / `lifecycle`

**先坏什么：**（1）神图进 AGENTS standing；（2）百科当 protocol；（3）覆盖率当成功指标。

### Decision delta（只改受影响行）

| 决策 | 原 | 现 |
|------|----|----|
| 全仓 mermaid 进 AGENTS | — | **拒绝**；删图判定：能从 standing/Map/机检推行为 → 不升格；生成依赖图 → generated 链，禁 standing（`diagram-policy`） |
| docs/architecture 百科一次写满 | — | **拒绝** scaffold 灌 protocol；留 unmanaged 或待 first-green 薄定向图 |
| 成功=覆盖率 100% | — | **拒绝**；仍用读集↓ / 假完成↓（`budgets` · anti B/E） |

未改：Mode、默认路径表、P0 落盘清单、promote_requires_human。
