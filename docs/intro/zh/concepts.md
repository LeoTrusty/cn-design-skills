# 核心概念

[English](../en/concepts.md) · [中文索引](./README.md)

权威细则在仓库 `meta/`（中文单一真相）；本文是摘要。跨 pack 怎么串 → [组合用法](./composition.md)。  
**一词一义（布局 / 维护）** → [`docs/protocol/glossary.md`](../../protocol/glossary.md)（定义真源；本页只扫读）。

## 名词扫读（仓布局）

新人最容易糊的几组；细则与「不要叫」以 glossary 为准。

| 怎么叫 | 人话 | 锚点 |
|--------|------|------|
| **pack** | 可安装的域插件（`packs/cn-*`） | [pack](../../protocol/glossary.md#pack) |
| **steward** | 家族治理面，**不是**域 pack | [steward](../../protocol/glossary.md#steward) |
| **meta** | 家族契约 + distill / evals 等维护机器 | [meta](../../protocol/glossary.md#meta) |
| **积木** | pack 里的一块 skill | [积木](../../protocol/glossary.md#block) |
| **壳** | skill 产品壳（skillware），不是 docs 协议 | [壳](../../protocol/glossary.md#shell) |
| **蒸馏** | ACCEPT 落到 `references/`；过程稿不进正文 | [蒸馏](../../protocol/glossary.md#distill) |
| **intro** | 给人看的介绍；**不是**归属真源 | [intro](../../protocol/glossary.md#intro) |

易混：`cn-skill-distill` / `cn-skill-evals`（meta）≠ `cn-skillware` / `cn-sw-*`（壳）。Product steward **未建**。

## 推理环（每个设计会话）

1. **Clarify** — 假设、具名拒做、MVP（2–4）、旅程空/错/拒  
2. **Quantify** — 用该域数字逼架构  
3. **Compose** — 按路由表 **invoke** 积木；跨 pack 用 handoff，禁止相对路径依赖  
4. **Trade-offs** — Decision | Solves | Worsens | Change it when…  
5. **Stress** — 故障 × 缓解表  
6. **Pivot** — 若信号 X → 只重画 Y（与 Stress 分节）

| Pack | 量化什么 |
|------|----------|
| product | 成功指标、假设置信、MVP 旅程数 |
| frontend | LCP/INP/CLS、路由 JS、API p95 |
| mobile | 冷启、包体积、离线、平台矩阵 |
| agent | 延迟、并发、token/成本、成功率 |
| backend | QPS、存储、带宽、SLO |
| delivery | 部署频率、前置时间、失败率、MTTR |
| skillware | 表面数、脚本门禁覆盖、配置三分、Tier→CI、宿主矩阵 |
| ai-dev | 人闸数、重试上限、证据等级、blast-radius（无 modules 专页） |

## 编排器 vs 积木 vs Pack 组合

- **`cn-*-design`**：编排器，管方法和合同。  
- **`cn-fe-*` / `cn-backend-*` …**：Pack **内**积木。  
- **Pack 间**：`cn-product-handoff` → 各域编排器；Skillware / Delivery 挂在链尾。见 [composition.md](./composition.md)。

## 定稿合同（摘）

缺 Decision / Stress / Pivot（以及前端远程 IO 的 Catalog+Interaction map）= **合同失败**。  
详见 `meta/REASONING-LOOP.md`、`meta/DESIGN-CONTRACT.md`。

## Settled 守恒

已标 `status: settled` 的 `docs/design/*`：**默认 patch**，改决策须命中 Change-it-when，并写 Decision delta。

## 审阅与蒸馏

| 协议 | 用途 |
|------|------|
| `cn-design-doc-review` | 审定稿合同 + 相对 prior 是否翻盘 |
| `cn-skill-distill` | 维护者蒸馏积木（非日常设计） |
| `cn-skill-evals` | 落地后 with-skill vs baseline |

各 pack 可有 `meta/design-doc-review.overlay.md`。
