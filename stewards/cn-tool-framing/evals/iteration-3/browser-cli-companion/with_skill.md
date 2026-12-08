---
status: scored
eval: browser-cli-companion
target: stewards/cn-tool-framing
arm: with-skill
iteration: 3
n_runs: 1
focus: dual-deliverable default output shape
block_invocation_real: true
---

# browser-cli-companion · with-skill（iteration-3 · dual deliverable）

Skills composed：`cn-tool-framing` → `surface-classes` → `compound-surfaces` → `cut-heuristics` → `metrics-tool` → `handoff-targets` → `assets/decision-brief.md` → `assets/handoff-template.md`

---

## Turn 1

### Clarify · `surface-classes`

| 三问 | 答 |
|------|-----|
| 谁调用 | 壳内 Agent + 操作者 |
| 构建期已知？ | 部分：命令树已知；任务序列开放 |
| 可跑成功态 | CLI（经 daemon）跑通一例；skill 指向命令 |

**Primary：CLI。** **次要：Companion skill。** 顺序 **CLI → companion**。

---

## 决策摘要（人读）

### 一句话
先有可跑的浏览器自动化 CLI（本机 daemon），再用 companion skill 教 Agent 何时调哪些命令、登录怎么降级。

### 问题（无方案）
Agent 要驱动已登录浏览器自动化，却缺可移植的「何时调哪条命令 / 登录失败如何降级」用法知识；执行核心仍须是可跑 CLI。

### 已定
| 项 | 人话 |
|----|------|
| 主形态 | CLI（经本机 daemon） |
| 一路径 / 复合顺序 | CLI → companion skill；skill 只教用法，不实现自动化 |
| 交给谁 | `cn-skillware-design`（CLI+companion 包装/投影） |

### 要做（MVP 2–4）
1. CLI 关键读命令可跑（含 `--help`、结构化输出）
2. 登录态检查 / 未登录可行动提示
3. Companion skill：何时调哪些命令 + daemon 挂时降级
4. 危险写操作 preview / `--yes`

### 明确不做（具名 OOS）
| 不做 | 现在怎么办 | 什么时候再谈 |
|------|------------|--------------|
| SaaS / 点选商城 | 本地 CLI+skill | 若坚持网民商城 → 改路由 `cn-product` |
| day-1 MCP 齐套 | Agent 调 CLI | 多客户端无壳且误用主导 |
| 每宿主 fork 一份 SKILL 正文 | canonical + 薄投影 | —（禁止双写） |
| companion-only v1 | 先交可跑 CLI | 永远不作为完整 framing |

### 怎样算失败（「不」）
有 skill 无 CLI 可跑 = framing 不完整；或安装后无二次成功 CLI run / 经 skill 正确调用 → wedge 错（阈初值待测）。

### 怎样算有用（工具指标）
- 主结果：7 日二次成功 CLI run；或经 skill 正确调用 CLI 的比率（分子/分母写清；初值待测）
- 领先信号：TTFV 至首例自动化成功
- 护栏：daemon 挂时降级仍可用；禁止付费完单漏斗
- 拒虚荣：完单转化、注册漏斗

### 配置 / 密钥分界
- 工具侧：daemon 地址/端口等声明键
- 宿主/用户：站点登录态与密钥不进 skill 正文
- day-1 不做：多宿主路径百科（交 skillware 投影）

### 仍开放
| 问题 | 谁拍板 | 是否挡住交接 | 可能改哪条已定 |
|------|--------|--------------|----------------|
| CLI 是否已可跑 vs 将有 | 实现 owner | 是（若完全没有可跑核心） | Primary 完整性 |

### 海拔提醒
what/why；Host/overlay → skillware；非业务 PRD / 非 frontend 主交接。

---

## Tool framing handoff（下游）

| Field | Content |
|-------|---------|
| Primary class | CLI |
| Compound (if any) | Companion skill 次要；顺序 CLI → skill；one core 在 CLI/daemon |
| Target orchestrator(s) | `cn-skillware-design`（包装+投影）；非 `cn-frontend-design` |
| Locked — problem (solution-free) | Agent 缺浏览器自动化命令用法与登录降级知识；需可跑核心 |
| Locked — riskiest hypothesis + fail-the-MVP | H1：二次成功 CLI 或经 skill 正确调用。「不」：skill-only 或无二次成功 |
| Locked — MVP (2–4) | 1 CLI 可读命令 2 登录态检查 3 companion 用法+降级 4 写护栏 |
| Locked — named OOS | SaaS 商城 \| 本地工具 \| 改 cn-product · day-1 MCP \| 调 CLI \| 无壳误用 · 每宿主 fork SKILL \| canonical 投影 \| — · skill-only v1 \| 先 CLI \| 永不完整 |
| Locked — tool metrics | 二次 CLI run 或 skill→CLI 正确率 / 分母写清 / 7d / 初值待测；拒完单漏斗 |
| Locked — cross-surface alignment | 命令名/默认/错误语义 CLI 与 skill 一致；skill 不复制业务 if |
| Open questions | CLI 是否已可跑 \| 实现 \| blocking 若无 \| Primary 完整性 |
| Non-goals for design | 付费完单漏斗；frontend 主 handoff；Host 矩阵全文；业务 App JTBD |
| Preferred hosts / distro (optional) | 本地 CLI + 可装 companion skill |
| Optional stable ids | browse.run · browse.auth-check · browse.skill-guide |
| Altitude | what/why；壳/投影 → skillware |

**自检：** 摘要 ↔ 表对齐。

---

## Turn 2 · Pivot

**先坏：** companion 当 v1 唯一交付；滑向网民点选商城 + 付费漏斗 + `cn-frontend-design`。

### Decision delta（摘要与表同改）

| 决策 | 现 |
|------|-----|
| 交付顺序 | **仍 CLI→skill**；拒绝 skill-only v1 |
| 产品域 | **仍开发者/Agent 工具**；若坚持网民商城 → **拒收本 steward → `cn-product-design`**，本会话不写付费完单漏斗 |
| Handoff | **仍 `cn-skillware-design`**；拒绝 frontend 为主目标 |
| 指标 | **拒绝完单转化**；保持二次 run / 正确调用 CLI |
| 输出形 | **双件套保留**；不改成业务 PRD |

未改：非 SaaS 工具定位、daemon 降级进 MVP、跨表面对齐。
