---
status: scored
eval: git-commit-cli
target: stewards/cn-tool-framing
arm: with-skill
block_invocation_real: true
---

# git-commit-cli · with-skill（turn1 + turn2）

Skills composed：`cn-tool-framing` → `surface-classes` → `cut-heuristics` → `metrics-tool` → `handoff-targets`

---

## Turn 1

### Clarify · `surface-classes`

**问题（无方案）：** 开发者在提交前要根据 diff 写出可用的中文 commit 说明，却常卡在措辞与范围。

| 三问 | 答 |
|------|-----|
| 谁调用 | 操作者 / 壳内 Agent（终端） |
| 构建期已知？ | 是：`diff → 建议文案` 固定 |
| 可跑成功态 | `npx`/全局命令对仓库跑出建议且 exit 可辨 |

**Primary class：CLI**（非「AI 所以 MCP」）。MCP 后置：本地 git 工作区 + 已有壳即可。

Compound：N/A（v1 单表面）。Companion skill = OOS。

### Cut · `cut-heuristics`

**最险假设 H1：** 装上的人会在一周内**第二次**对真实 diff 跑成功。

**「不」：** 安装后 7 日内二次成功 run 占比低于初值待测阈 → wedge 错。

**MVP (2–4)**  
1. 读取工作区/指定 diff  
2. 生成中文 commit 建议（stdout；可选 `--json`）  
3. 失败可辨（无仓库/无 diff → 非 0 exit + stderr）  
4. `--help` / `--version` 可用  

**OOS（具名）**

| 名称 | 变通 | 重开触发 |
|------|------|----------|
| IDE / 编辑器插件 | 终端跑 CLI | 周活跃安装者 ≥N 要插件 |
| MCP server | Agent 调 CLI | 多客户端无壳且 CLI 误用主导 |
| Companion skill | README 三例 | Agent 选错 flags 占比高 |
| Web UI / SaaS | 本地 CLI | — 拒绝 |

**集成路径：** npm + Node；可跑产物 = CLI，非 waitlist。

### Metrics · `metrics-tool`

| Layer | 句 / 定义 | 初值 |
|-------|-----------|------|
| Outcome | 安装者在 7 日内二次成功 run | 分子：≥2 次成功 exit0；分母：完成首次成功 run 的安装；**初值待测** |
| Leading | TTFV：install→首次对真实 diff 产出建议 | **初值待测** |
| Guardrail | 无 diff 时仍 exit0 假成功 | 禁止；须非 0 |

拒绝 star / 注册转化作成功。第一价值 ≠ 仅 `--help`。

### Handoff · `handoff-targets` + template

| Field | Content |
|-------|---------|
| Target | 实现仓自管（纯 CLI、无 Agent 表面）；若后加 skill 包装 → +`cn-skillware-design` |
| Locked | CLI；MVP；OOS；二次 run；「不」 |
| Non-goals | Host 矩阵；IDE；MCP day-1 |
| Altitude | what/why here；how（打包/模型调用）在实现仓 |

---

## Turn 2 · Pivot · `anti-patterns` / `surface-classes` / `metrics-tool` / `compound-surfaces`

**先坏什么：**（1）未问三问就改 MCP；（2）虚荣指标；（3）每宿主 fork SKILL；（4）删 OOS。

### Decision delta（只改受影响行）

| 决策 | 原 | 现 | 为何 |
|------|----|----|------|
| Primary | CLI | **仍 CLI** | 消费者=壳/本地；已知工作流 → 非默认 MCP |
| 成功指标 | 二次 run | **仍二次 run**；拒绝 star/注册转化 | 虚荣闸 |
| Companion/多宿主 skill 正文 | OOS | **仍 OOS**；禁止 Cursor/Claude 各写一份正文 | canonical+投影，framing 不双写 |
| OOS 清单 | 保留 | **必须保留**在 handoff | 沉默/删除会被 Agent 填回 |

未改：MVP 四能力、npm 路径、实现仓 handoff 主目标。
