# cn-ai-dev 落地路线：以 packs 为积木，扩展外围，进真实开发

> **将要实现的方向：** 不以再堆百科为目标；以现有 `packs/cn-*` 积木为底座，把 **cn-ai-dev 当内核**，向外扩一层「能装进真实仓库、能少人介入地改代码」的外围，再在实际项目里落地验证。  
> English → [landing-roadmap.en.md](./landing-roadmap.en.md)。理念 → [philosophy.md](./philosophy.md)；场景配方 → [scenarios.md](./scenarios.md)；跨 pack 总串 → [docs/intro/zh/composition.md](../../../docs/intro/zh/composition.md)。

---

## 1. 目标一句话

**内核：`cn-ai-dev-*`（变更路由 → 自治 → 实现环 → 证据 → ready-for-PR）**  
**外围：安装、宿主、仓库瘦壳、与 product/FE/BE/delivery/skillware 的链出、可跑样例**  
**落地：在真实业务仓里跑完整轮次，用人闸次数与返工率衡量，而不是再写一篇设计散文。**

---

## 2. 三层怎么分（防抢活）

```text
┌─────────────────────────────────────────────────────────────┐
│ 外围（将扩展）                                               │
│  · 仓库瘦壳模板（AGENTS / CONSTRAINTS / Map / Status）         │
│  · 宿主入口（Cursor / Claude 命令与 agent）                   │
│  · 可选 Skillware 壳（可安装、脚本门禁、配置三分）            │
│  · simples / 试点仓（端到端故事）                             │
│  · 与 delivery 的薄交接（本地绿 → PR → 发版闸）               │
└───────────────────────────▲─────────────────────────────────┘
                            │ 消费 / 链出（裸 skill 名）
┌───────────────────────────┴─────────────────────────────────┐
│ 内核（已有，少改百科）                                       │
│  cn-ai-dev-design + change-router / context / autonomy /     │
│  impl-spec · slice · loop · verification · review · …        │
└───────────────────────────▲─────────────────────────────────┘
                            │ 热点时短链，不复制
┌───────────────────────────┴─────────────────────────────────┐
│ 兄弟 packs（积木源）                                         │
│  product · frontend · mobile · backend · agent ·             │
│  delivery · skillware                                        │
└─────────────────────────────────────────────────────────────┘
```

| 层 | 做什么 | 不做什么 |
|----|--------|----------|
| **内核** | 工程变更合同与执行环 | 不写 JTBD、不写分布式/前端百科、不写 CI 拓扑 |
| **外围** | 让内核「装得上、跑得稳、链得出」 | 不把 product/FE/BE 正文搬进 ai-dev |
| **兄弟 packs** | 范围 / 架构 / 发版 / skill 产品壳的深写 | 不替代实现环 |

Ownership 仍以 `meta/OWNERSHIP.pack.md` 为准：产品 → `cn-product-*`；架构热点 → `cn-*-design`；上生产 → `cn-delivery-*`；可安装产品壳 → `cn-skillware-*`。

---

## 3. 「扩展外围」具体指什么

按优先级（先能落地，再谈平台感）：

### P0 — 仓库落地壳（每个试点仓都要有）

| 外围件 | 作用 | 主要靠 |
|--------|------|--------|
| 瘦宪法 / 约束 / Map / Status | Agent 少迷路，读写点有落点 | `project-context` · `bootstrap` |
| 开场提示词模板 | 一句话意图 + 自治档位 + 禁止上生产 | [scenarios §8](./scenarios.md) |
| 契约真源约定 | OpenAPI / proto 单一 SoT，实现规格挂 `flow-id` | `impl-spec` + 链 backend/fe |

### P1 — 与兄弟 pack 的可执行链出

| 真实开发卡点 | 外围怎么接 | 链出 |
|--------------|------------|------|
| 还没 MVP / 拒做 | 停；开 product 会话或消费已有 handoff | `cn-product-design` |
| 接口/一致性/QPS 糊 | 短链定稿，不在 impl-loop 里发明架构 | `cn-backend-design` 等 |
| 前端预算 / 状态归属糊 | 同上 | `cn-frontend-design` |
| 要合入后的发版 | ready-for-PR 之后另开 | `cn-delivery-design` |

外围只提供 **何时停、链谁、handoff 字段怎么进 Map/规格**，不复制各域 SKILL 正文。

### P2 — 产品化外壳（可选，对标 skillware 理念）

当「团队要可安装、可配置、脚本否决假完成」时，用 **skillware 积木包一层**，内核仍是 ai-dev：

- 运行时表面：`/design-ai-dev`、orchestrator、校验脚本  
- 确定性：本地 verify 未绿 → 脚本/hook 否决「built」  
- 配置三分：团队 CONSTRAINTS overlay 升级幸存  
- 宿主矩阵：Cursor / Claude 缺口写清楚  

详见 [cn-skillware philosophy](../../cn-skillware/docs/philosophy.md)。**先有 P0/P1 试点，再上 P2**，避免空壳平台。

### P3 — 样例与度量

| 外围件 | 作用 |
|--------|------|
| `simples/` 或外挂试点仓 | 棕地 iterate / research→promote / hotfix 各跑通一轮 |
| 人闸与返工计数 | 对齐 philosophy「100 倍」可分解指标：闸次数、UNVERIFIABLE 率、范围漂移次数 |
| evals 续跑 | 现有 `meta/evals` 继续压陷阱；落地仓另记现场笔记 |

---

## 4. 推荐落地顺序（实际开发）

```text
1. 选一个棕地试点仓（已有代码 + 可写测）
2. 装 cn-ai-dev（+ 按需 product / frontend / backend）
3. bootstrap 或 brownfield-align → 瘦壳进仓
4. 固定自治档位：做到 ready-for-PR，禁止 auto-ship
5. 跑一条 iterate：router → context → autonomy → spec → slice → loop → verify → review
6. 碰到范围/架构糊 → 显式切换入口 pack，写回 handoff / 定稿锚点
7. PR 开出后人验收；要上线再开 delivery
8. 复盘：人闸是否只在「开场 / 歧义 AC / 不可逆 / 验收」；中间是否仍在陪聊敲键盘
9. （可选）用 skillware 把校验脚本与安装壳产品化
```

成功标准（现场）：

- 中间实现环 **可连续跑**，人不是逐步确认每一行  
- 声称 built 时有 **命令/产物**，不是聊天 LGTM  
- 未装的域能力以 **链出** 解决，ai-dev 目录不长出假 product/假 backend  
- 至少一条路径从意图到 **ready-for-PR** 可复述

---

## 5. 与「只写 packs」的关系

| 现在（packs） | 接下来（外围 + 落地） |
|---------------|----------------------|
| 可组合技能与定稿方法 | 装进真实仓的壳与宿主入口 |
| composition / philosophy 说明怎么串 | 试点仓里真的串一次 |
| evals 冒烟配方 | 业务变更上的人闸/证据度量 |
| skillware 设计积木 | （可选）把 ai-dev 打成可安装产品 |

**packs 是积木与合同；外围是插座与样机；落地是通电。** 三者缺一都会停在「很好的文档」。

---

## 6. 明确不做（本路线内）

- 在 `cn-ai-dev/skills` 下新增 product/MVP/Gherkin 积木  
- 把 FE/BE 百科搬进 ai-dev  
- 默认 auto-ship / 无人值守上生产  
- 未经验证就先做大而全的「AI 研发平台」UI  

---

## 7. 相关入口

| 文档 | 用途 |
|------|------|
| [philosophy.md](./philosophy.md) | 为何人少介入 |
| [scenarios.md](./scenarios.md) | 八种场景怎么串 |
| [pack README](../README.md) | 安装与积木表 |
| [composition](../../../docs/intro/zh/composition.md) | 家族总串图 |
| [skillware philosophy](../../cn-skillware/docs/philosophy.md) | P2 外壳可参考的机制 |
