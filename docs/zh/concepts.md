# 核心概念

[English](../en/concepts.md) · [中文索引](./README.md)

权威细则在仓库 `meta/`（中文单一真相）；本文是傻瓜版摘要。

## 推理环（每个设计会话）

1. **Clarify** — 假设、具名拒做、MVP（2–4）、旅程空/错/拒  
2. **Quantify** — 用该域数字逼架构（见下表）  
3. **Compose** — 按路由表 **invoke** 积木 skill，禁止凭记忆瞎编  
4. **Trade-offs** — Decision | Solves | Worsens | Change it when…  
5. **Stress** — 故障 × 缓解表（Weakest 一句话不能顶替）  
6. **Pivot** — 若信号 X → 只重画 Y（与 Stress 分节）

| Pack | 量化什么 |
|------|----------|
| product | 成功指标、假设置信、MVP 旅程数 |
| frontend | LCP/INP/CLS、路由 JS、API p95 |
| mobile | 冷启、包体积、离线、平台矩阵 |
| agent | 延迟、并发、token/成本、成功率 |
| backend | QPS、存储、带宽、SLO |
| delivery | 部署频率、前置时间、失败率、MTTR |
| ai-dev | 人闸数、重试上限、证据等级、blast-radius、不可逆清单 |
| skillware | 表面数、脚本门禁覆盖、配置三分、Tier 进 CI、宿主矩阵 |

## 编排器 vs 积木

- **`cn-*-design`**：编排器，管方法和合同。  
- **`cn-fe-*` / `cn-backend-*` …**：积木，管某一关切的选项与权衡。  
- Agent 应 **按名加载积木**，不要把整本百科背进上下文。

## 定稿合同（摘）

缺 Decision / Stress / Pivot（以及前端远程 IO 的 Catalog+Interaction map）= **合同失败**。  
详见 `meta/REASONING-LOOP.md`、`meta/DESIGN-CONTRACT.md`。

## Settled 守恒

已标 `status: settled` 的 `docs/design/*`：**默认 patch**，改决策须命中 Change-it-when，并写 Decision delta。  
只剩 Clarify 的残壳：先 **A 恢复先验** 或 **B 改 draft/supersede**，禁止「先前无架构 → add」假连续。

## 审阅与蒸馏

| 协议 | 用途 |
|------|------|
| `cn-design-doc-review` | 审定稿是否满足合同 + 相对 prior 是否翻盘 |
| `cn-skill-distill` | 维护者蒸馏/加深积木正文（非日常设计） |

各 pack 可有 `meta/design-doc-review.overlay.md` 放域特化闸。
