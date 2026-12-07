# Reasoning loop（域无关）

每个 pack 的 orchestrator 必须实现同一六步环（可迭代回跳）：

1. **Clarify** — 功能 / 非功能 / 明确 out-of-scope；挑 2–4 个核心能力。
2. **Quantify** — 用该域的「数字」逼出架构（见下表）。
3. **Compose** — 按路由表 **invoke** 积木 skill；默认最便宜能过约束的方案。
4. **Trade-offs** — 每项重大决策：`solves / worsens / when-to-change`。
5. **Stress** — 失败、降级、恢复；假设每个组件都会坏。
6. **Pivot** — 约束变化时点名失效假设，只重画受影响部分。

## 各域量化什么

| Pack | 量化 |
|------|------|
| frontend | 首屏/TTI 预算、关键路径数、状态面、bundle 体积 |
| mobile | 冷启、包体积、离线、电量、目标平台矩阵 |
| agent | 工具延迟、并发会话、token/成本、成功率、上下文窗 |
| backend | QPS、存储、带宽、工作集、SLO/延迟 |
| delivery | 部署频率、变更前置时间、变更失败率、MTTR、环境晋升路径 |
| product | 成功指标与时间窗、假设置信/风险、MVP 旅程数（2–4）、具名拒做 |
| ai-dev | 人闸数量、重试上限、证据等级、blast-radius、不可逆动作清单 |
| skillware | 运行时表面数、脚本门禁覆盖率、配置层（安装态/覆盖/产物）是否拆清、Tier1–3 进 CI 数、宿主矩阵规模 |

## 强制产出章节（Loop → Doc；不可被摘要顶替）

编排收尾与 `docs/design/` 定稿必须能映射到下表。缺任一 **Required** 行 = 合同失败（与缺决策表同级）。  
**Weakest 单句不能替代 Stress 表；「以后再说」不能替代 Pivot 列表。**

| 环步骤 | 定稿中的强制块 | 最低形状 | 不可被…顶替 |
|--------|----------------|----------|-------------|
| Clarify | 一句话范围 + 假设表 | 表或等价清单 | 仅口号式愿景 |
| Clarify | **Named out-of-scope** | ≥3 条具名排除，或显式写「除 YAGNI 无额外排除」并列出已拒方案 | 「等等再说」 |
| Clarify | MVP 能力（2–4）+ 旅程/屏幕图 | 每条旅程或屏幕含 **空/错/拒**（或显式 N/A） | 只列快乐路径 |
| Quantify | **数字/预算表** | 带单位 + 假设（设备/网络/负载）；**收紧/放宽**相对域默认门或上文须有据，或标「初值待测」 | 「要快」；**无来源的假精确收紧** |
| Compose | 积木打标章节 | 标题含 owning skill（见各 pack Heading provenance） | 无主名散文 |
| Compose* | **状态三分**（若存在远程+UI） | URL/路由 \| client \| remote/server cache | 混在一坨「用了某某库」 |
| Compose* | **远程 IO：Catalog + Interaction map** | 见各 pack data/networking skill Required output；BFF=skip 仍列 ops | 「用 Query/facade」一句 |
| Trade-offs | **Decision 表** | ≥1 行/重大决策；Change it when = 可观测触发；开放式设计优先 **Pass-1 显式决策锁** 再填细节 | 利弊散文；边写边翻盘 |
| **Stress** | **故障 × 缓解表** | ≥5 行（或关键依赖全覆盖）；含降级/恢复；**独立章节**（勿与 Pivot 糊成一段摘要） | Weakest 单句、Toast 清单 |
| **Pivot** | **触发列表** | ≥3 条：若 X（信号）→ 只重画 Y；**独立于 Stress** | 「看情况再改」；被 Stress 兼写顶替 |
| 收尾 | Weakest point | 一句诚实短板；**优先点名 Clarify/Quantify 已写明的张力**（可并列新热点，不可顶替） | 营销句；只追本轮新热点、丢掉已声明冲突 |
| 收尾 | Skills composed | 实际 invoke 的积木名 | 路由表抄写未用项 |
| Settled* | 结构图 | 与文字决策一致 | logo 墙 |
| Settled 修订* | **Decision delta** | 见下节 | 无触发全文重写 |

\* 仅当该关切在范围内 / 文档 `status: settled` 时强制。  
旅程/屏幕的 **空/错/拒**：优先 **分旅程表**（每行空|错|拒或 N/A）；一段快乐路径名 + 文末括号罗列 = 弱形态，审阅可判合同偏弱。

## Settled 守恒（默认 patch）

当目标 `docs/design/*`（或用户指定定稿）已标 **`status: settled`**（或等价「已定稿」）：

1. **默认按章节 patch**；全文重写需要用户明确许可或指令含 `rewrite`。
2. 改动任一既有 **Decision** 行之前：核对其 **Change it when…**；触发未满足 → **KEEP**。
3. 「Prefer cheapest」**不得**覆盖未触发的 settled 决策；cheapest 只适用于尚未定稿的空白。
4. 交付必须附 **Decision delta**（可与主决策表分列）：

| Decision | Prior | New | Trigger evidence | Action |
|----------|-------|-----|------------------|--------|
| … | … | … | 命中 / **未命中** | keep / change / drop |

无 delta 的 settled 覆盖 = 合同失败。

### 残壳 / 截断 settled（禁止假装连续）

若标头仍为 **`status: settled`**（或「已定稿」），但正文 **明显缺少** 合同 Required 的 Compose / Decision /（范围内）Catalog·map / Stress·Pivot 等大块——例如工作区只剩 Clarify/产品形态——**禁止**直接 cheapest 填满后再写 delta「先前无架构决策 → add」。必须先二选一（写进回复/定稿开头）：

| 路径 | 何时 | 动作 |
|------|------|------|
| **A. 恢复再 patch** | 存在可指先验（`git` HEAD、用户指定旧版、附件） | 以该先验为 Prior；只补缺口；遵守上表 Settled 守恒 |
| **B. 显式 greenfield** | 用户只要产品壳重做、或无法/不愿恢复先验 | 将 status 改为 **`draft`** / **`supersede`**（或等价）；Decision 表按新设计重建；**禁止**「补全 settled」话术；delta 仅记录 status 变更与「无 Prior 架构行」 |

「工作区被删只剩产品形态」≠「历史上从未有过 Decision」。路径 B 是诚实重开，不是 settled 连续修订。

## 两遍 Compose（注意力预算；域无关）

开放式设计（尤其多积木）禁止单回合「边想边删决策」：

1. **Pass-1：** 章节骨架 + 假设/out-of-scope + 数字表 + **完整 Decision 表（显式决策锁）** + 空的 Stress/Pivot 壳（行标题可先占位；两壳分列）。
2. **Pass-2：** 按积木填充 catalog/map/状态机/错误等；**默认锁定 Pass-1 决策**；只有写明 trigger evidence 才允许改决策。
3. 若存在上一版 settled：Pass-2 末尾或 Pass-3 只做 **delta 核对**。路径 B greenfield 则无 Prior 架构行可 keep。

## 协作

设计讨论是工作会话：提出 → 邀请批评 → 实时改。不要背成品图。

Orchestrator 细则与关门清单见 `meta/DESIGN-CONTRACT.md`（Orchestrator 产出合同）与各 `cn-*-design` Answer contract。
