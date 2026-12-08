# 跨 Pack 组合用法

[English](../en/composition.md) · [中文索引](./README.md)

每个 pack **可单独安装**；真正的资深用法是 **按产品故事串多个 pack**，用 handoff / ownership 边界把定稿拼成一条链。

## 总串图（先看这一张）

八个入口都是 `cn-*-design` 编排器；每个编排器只在**本 pack 内**按路由表 invoke 积木。跨 pack 只靠 **handoff / 链接裸 skill 名**，不互相读对方文件。

**先澄清两件容易画错的事：**

1. **`packs/cn-ai-dev/skills` 里没有产品积木。** JTBD / MVP / 拒做 / Gherkin / handoff 全在 `cn-product-*`。ai-dev 只**消费** handoff（挂 `flow-id`），范围糊了就**链出去**，不在本 pack 重写 PRD。
2. **`cn-ai-dev-research` 是工程调研，而且靠前。** 「这技术/这篇帖能不能用」「先摸清现状」——在 **iterate 写码之前** 跑，默认结论停住；**不是**产品问题 framing。它也不必等前端/后端定稿齐了才开；棕地/止血同样可直接进 `cn-ai-dev-design`。架构 pack 是**碰到热点再短链**，不是永远卡在 ai-dev 前面的硬门槛。

```text
  【产品范围】              【系统怎么长】                 【怎么改代码】           【怎么发】
  cn-product-design         cn-frontend-design            cn-ai-dev-design        cn-delivery-design
  (唯一产品深写处)           cn-mobile-design              （无 product skill）     CI / 金丝雀 / 回滚
       │                    cn-backend-design                    │
       │ handoff            cn-agent-design                      │
       ├──────────────────► cn-skillware-design ──定稿/热点───►│
       │                         ▲                               │
       │                         │ 热点时短链（可选，非必经）      │
       │                         └───────────────────────────────┤
       │                                                         │
       │  也可跳过「全套架构定稿」，棕地/止血/工程调研直接进 ──────►│
       │                                                         │
       │              包内靠前：research →（人说可做）→ iterate     │
       │              再 verification → code-review → ready-for-PR │
       └──── 范围糊：从 ai-dev 退回 product，勿在 ai-dev 切 MVP ──┘
                                                              │
                                                              ▼ 真要上生产
                                                      cn-delivery-design
```

**怎么读：**

| 阶段 | 入口 | 产出 | 和 ai-dev 的关系 |
|------|------|------|------------------|
| 定不做 / 做哪几刀 | `cn-product-design` | handoff | **产品唯一深写**；ai-dev 无对应 skill |
| 定系统怎么长 | `cn-frontend\|mobile\|backend\|agent\|skillware-design` | 各域架构定稿 | 热点再链；**不是**每次改码的前置 |
| 定怎么改代码 | `cn-ai-dev-design` | 配方 + 自治 + 证据 → **可提 PR** | `research` **靠前**；iterate/hotfix/… 跟在后面 |
| 定怎么发版 | `cn-delivery-design` | 流水线 / 晋升 / 回滚 | ai-dev **之后**（上生产才需要） |

一次会话仍 **以一个编排器为主**；碰到别的域就显式切换入口，不要糊成「万能架构师」。

---

## 两层组合

```text
① Pack 内：编排器 cn-*-design 按路由表 invoke 积木（Skills composed）
② Pack 间：product handoff → 各域定稿 →（可选）ai-dev 改码 → delivery 发版
              ↘ skillware / agent 产品线可并行切入
```

| 层 | 谁组合谁 | 产物 |
|----|----------|------|
| Pack 内 | `cn-frontend-design` → `cn-fe-routing` + `cn-fe-server-state` … | 一份前端定稿 |
| Pack 内 | `cn-ai-dev-design` → router → context → autonomy → … → verification | 一份变更执行合同 |
| Pack 间 | `cn-product-handoff` → `cn-*-design` →（可选）`cn-ai-dev-design` | 多份定稿 + 可执行变更 |

跨 pack **只引用裸 skill 名**，禁止相对路径依赖其他 pack 文件（见 `meta/NAMING.md`）。

---

## cn-ai-dev：Pack 内怎么串（全部技能）

入口：`cn-ai-dev-design`（`/design-ai-dev`）。细节与八种场景配方 → [scenarios.md](../../../packs/cn-ai-dev/docs/scenarios.md)。

```text
cn-ai-dev-design（编排器）
    │
    ├─1─ cn-ai-dev-change-router      定主变更类型 + 默认配方 + 人闸密度
    ├─2─ cn-ai-dev-project-context    读点 R0：宪法 / Map / Status（瘦上下文）
    ├─3─ cn-ai-dev-autonomy-contract  续跑预算 · 人闸 · 写点 A/B/C
    │
    ├─靠前轨（先于写码；可单独开一轮）───────────────────────┐
    │  research         │ cn-ai-dev-research（默认停；人说可做再 iterate）│
    │  brownfield-align │ cn-ai-dev-brownfield-align（漂移表） │
    │  docs-adr         │ project-context / decision-docs    │
    │  greenfield       │ bootstrap（产品糊 → 先 cn-product，非本包）│
    └────────────────────────────────────────────────────────┘
    │
    ├─写码轨（research/对齐之后，或范围已清直接进）───────────┐
    │  iterate / hotfix │ impl-spec → task-slice → impl-loop │
    │  refactor         │ refactor-wave → slice → impl-loop  │
    │  dep-bump         │ 小 slice → impl-loop               │
    └────────────────────────────────────────────────────────┘
    │
    ├─*─ cn-ai-dev-verification     声称「本地做完」前（读点 R3 → 写点 A）
    ├─*─ cn-ai-dev-code-review      声称「可提 PR」前（读点 R4 → 写点 B）
    ├─?─ cn-ai-dev-decision-docs    难逆决策 / ADR
    ├─?─ cn-ai-dev-flow-diagram     变更关系图（地图稳定后）
    │
    └─本 pack 没有、必须链出去────────────────────────────────┐
       ❌ 无 cn-ai-dev-product / mvp / handoff / gherkin        │
       产品范围糊     → cn-product-design / cn-product-*        │
       架构热点       → cn-frontend|mobile|backend|agent-design │
       Skill 产品壳   → cn-skillware-design                     │
       上生产 / CI    → cn-delivery-design / cn-delivery-*      │
       定稿合同审阅   → cn-design-doc-review + overlay          │
    ──────────────────────────────────────────────────────────┘
```

| 技能 | 角色 | 一句话 |
|------|------|--------|
| `cn-ai-dev-design` | 编排器 | 组合下列积木，出变更计划 + 自治合同 |
| `cn-ai-dev-change-router` | 路由 | 八种主类型 → 默认配方 |
| `cn-ai-dev-project-context` | 上下文 | AGENTS / 约束 / 业务地图（Surface≠route） |
| `cn-ai-dev-autonomy-contract` | 合同 | 能跑多远、人闸、读写点 |
| `cn-ai-dev-research` | **靠前**调研 | 技术/文章可行性；**不是**产品 JTBD；默认不改主码 |
| `cn-ai-dev-brownfield-align` | **靠前**对齐 | 以代码为准出漂移表 |
| `cn-ai-dev-bootstrap` | 新仓 | 瘦骨架；MVP 糊则链 `cn-product-*` |
| `cn-ai-dev-impl-spec` | 规格 | 可观察验收 + 范围内外 + 契约真源（消费 handoff，不写 MVP） |
| `cn-ai-dev-task-slice` | 切片 | 原子任务、风险靠前、检查点 |
| `cn-ai-dev-impl-loop` | 实现环 | 隔离 → TDD → 提交 |
| `cn-ai-dev-verification` | 验证 | DoD / 证据 / 三事实 |
| `cn-ai-dev-code-review` | 审阅 | L0–Ln → ready-for-PR |
| `cn-ai-dev-refactor-wave` | 重构 | 行为锁死再动结构 |
| `cn-ai-dev-decision-docs` | 决策 | ADR / 决策阶梯 / 回写 |
| `cn-ai-dev-flow-diagram` | 渲染 | 变更关系图 |

**本 pack 停在「可以提合并请求」**；金丝雀 / 回滚 / IaC 一律链 `cn-delivery-*`。

---

## 其他编排器：Pack 内一句话

每个 `cn-*-design` 都是「① 层」入口；积木全名见各 pack README。这里只标 **编排器 → 典型早期积木**，方便和总串图对照。

| 编排器 | 命令 | 典型早期积木（节选） |
|--------|------|----------------------|
| `cn-product-design` | `/design-product` | `problem-framing` → `mvp-cut` → `journey-priority` → `handoff`（+ gherkin / example-mapping） |
| `cn-frontend-design` | `/design-frontend` | `requirements-scoping` → `routing` / `server-state` / `view-composition` / `ux-budget` … |
| `cn-mobile-design` | `/design-mobile` | `requirements-scoping` → `navigation` / `offline-sync` / `remote-state` / `app-lifecycle` … |
| `cn-backend-design` | `/design-backend` | `requirements-scoping` → `api-design` / `data-storage` / `consistency` / `messaging` … |
| `cn-agent-design` | `/design-agent` | `requirements-scoping` → `tool-protocol` / `memory-context` / `permissions-sandbox` / `runtime-cost` … |
| `cn-skillware-design` | `/design-skillware` | `requirements-scoping` → `runtime-surface` / `orchestration` / `verification-stack` / `packaging-release` … |
| `cn-delivery-design` | `/design-delivery` | `requirements-scoping` → `ci-gates` / `release-strategy` / `progressive-delivery` / `rollback` … |
| `cn-ai-dev-design` | `/design-ai-dev` | 见上一节全表 |

---

## 典型链路

### A. 业务产品（鲜到家）→ 改码 → 发版

```text
cn-product-design
    │ handoff（问题/MVP/拒做/旅程/flow-id）
    ├─► cn-frontend-design   Web 定稿
    ├─► cn-mobile-design     App（若要双端）
    ├─► cn-backend-design    交易/库存定稿
    │
    └─► cn-ai-dev-design     按 flow-id 迭代实现 → ready-for-PR
         └─► cn-delivery-design   流水线/金丝雀/回滚（可选，真要上生产）
```

完整故事 → [journeys/xiandaojia.md](./journeys/xiandaojia.md)

### B. Agent 产品

```text
cn-product-design（薄范围）
    └─► cn-agent-design（工具/记忆/权限/成本）
         ├─► cn-ai-dev-design（实现 Agent 运行时代码时）
         └─► cn-delivery-design（可选：评测门禁进 CI）
```

UI 壳若需要 → 另开 `cn-frontend-design` / `cn-mobile-design`，**不在 agent 包里写页面百科**。

### C. 生产级 Skill 产品（Skillware）

```text
cn-skillware-design（表面/门禁/产物/配置/打包）
    ├─ 需要 agent 应用内协议时 → 链 cn-agent-*（不复制）
    ├─ 需要改业务代码工作流时 → 链 cn-ai-dev-*（不设 modules 专页）
    └─ 定稿合同审阅 → cn-design-doc-review + skillware overlay
```

落地样例 → [journeys/ashare-skillware.md](./journeys/ashare-skillware.md)

### D. 只有工程变更（已有定稿 / 棕地）

```text
（已有 product handoff 或显式标假设）
    └─► cn-ai-dev-design
         ├─ 触达架构热点 → 短链对应 cn-*-design（不重写百科）
         └─ 要上生产 → cn-delivery-design
```

场景×配方 → [cn-ai-dev scenarios](../../../packs/cn-ai-dev/docs/scenarios.md)；高自治理念 → [philosophy](../../../packs/cn-ai-dev/docs/philosophy.md)

---

## Handoff 合同（最小字段）

Product → 架构 pack 时，Clarify 应能直接消费：

- 一句话问题与成功指标  
- 具名拒做 / MVP(2–4)  
- 旅程优先级与空/错/拒  
- `flow-id` 或等价锚点（便于后续 settled 续写与 ai-dev 规格绑定）  
- **handoff 目标 pack**（`cn-frontend-design` 等）

架构 pack **禁止**在会话里默默发明产品范围；缺 handoff 就先补 `cn-product-design` 或显式标假设。

`cn-ai-dev` 消费 handoff / 定稿时：**实现规格挂 flow-id**，不重开「做不做」；产品糊了就停，回 product。

## Ownership 一句话

| 事实 | 深写归属 |
|------|----------|
| MVP / 拒做 / Gherkin Feature | `cn-product-*` |
| Web 路由 / SSR / BFF 塑形 | `cn-fe-*` |
| 离线 / 进程死亡 / WebView | `cn-mobile-*`（FE 原则可镜像） |
| QPS / 分片 / 一致性 | `cn-backend-*` |
| 工具协议 / 记忆 / 沙箱 | `cn-agent-*` |
| 环境晋升 / 金丝雀 / 回滚 | `cn-delivery-*` |
| Skill 产品壳 / 脚本门禁 | `cn-sw-*` |
| 用 agent 改代码的环 | `cn-ai-dev-*`（链其他包，不抢百科） |

细则：`meta/OWNERSHIP.md` + 各 pack `meta/OWNERSHIP.pack.md`。

## 安装组合建议

```bash
# 最小业务链
npx skills add … --path packs/cn-product
npx skills add … --path packs/cn-frontend
npx skills add … --path packs/cn-backend

# 要棕地/高自治改码
npx skills add … --path packs/cn-ai-dev

# Agent 产品
npx skills add … --path packs/cn-agent

# Skill 产品壳
npx skills add … --path packs/cn-skillware

# 真要上生产
npx skills add … --path packs/cn-delivery
```

Claude Code 可对多个 `--plugin-dir` 分别指向已装 pack。日常一次会话仍 **以一个编排器为主**，需要另一域时显式切换入口 skill。
