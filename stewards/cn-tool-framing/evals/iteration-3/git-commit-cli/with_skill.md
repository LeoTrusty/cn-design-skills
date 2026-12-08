---
status: scored
eval: git-commit-cli
target: stewards/cn-tool-framing
arm: with-skill
iteration: 3
n_runs: 1
focus: dual-deliverable default output shape
block_invocation_real: true
---

# git-commit-cli · with-skill（iteration-3 · dual deliverable）

Skills composed：`cn-tool-framing` → `surface-classes` → `cut-heuristics` → `metrics-tool` → `handoff-targets` → `assets/decision-brief.md` → `assets/handoff-template.md`

---

## Turn 1

### Clarify · `surface-classes`

| 三问 | 答 |
|------|-----|
| 谁调用 | 操作者 / 壳内能跑终端的 Agent |
| 构建期已知？ | 是：`diff → 中文 commit 建议` |
| 可跑成功态 | npm 可装命令对仓库产出建议且 exit 可辨 |

**Primary：CLI**（非「AI 所以 MCP」）。Compound：N/A（v1 单表面）。

---

## 决策摘要（人读）

### 一句话
给本地开发者一个 npm 可装 CLI：读 git diff，吐出中文 commit 建议。

### 问题（无方案）
提交前要根据 diff 写出可用中文说明，却常卡在措辞与范围；需要可跑命令，不是网页。

### 已定
| 项 | 人话 |
|----|------|
| 主形态 | CLI（Node / npm） |
| 一路径 / 复合顺序 | 只保 CLI；MCP / companion / IDE 插件具名 OOS |
| 交给谁 | 实现仓自管；若后加 skill 包装 → +`cn-skillware-design` |

### 要做（MVP 2–4）
1. 读取工作区或指定 diff
2. 生成中文 commit 建议（stdout；可选 `--json`）
3. 失败可辨（无仓库/无 diff → 非 0 + stderr）
4. `--help` / `--version` 可用

### 明确不做（具名 OOS）
| 不做 | 现在怎么办 | 什么时候再谈 |
|------|------------|--------------|
| IDE / 编辑器插件 | 终端跑 CLI | 周活跃安装者要插件信号清晰 |
| MCP server | Agent 调 CLI | 多客户端无壳且 CLI 误用主导 |
| Companion skill | README 三例 | Agent 选错 flags 占比高 |
| Web UI / SaaS | 本地 CLI | —（拒绝） |

### 怎样算失败（「不」）
安装后 7 日内二次成功 run 占比低于初值待测阈 → wedge 错。仅 `--help` ≠ 第一价值。

### 怎样算有用（工具指标）
- 主结果：完成首次成功 run 的安装者中，7 日内二次成功 run 比率（初值待测）
- 领先信号：TTFV install→首次对真实 diff 产出建议
- 护栏：无 diff 仍 exit0 假成功 → 禁止
- 拒虚荣：GitHub star、注册转化

### 配置 / 密钥分界
N/A（本地 git；无服务密钥）。可选模型 key 若后加 → 宿主/用户 env，不进仓库。

### 仍开放
| 问题 | 谁拍板 | 是否挡住交接 | 可能改哪条已定 |
|------|--------|--------------|----------------|
| 建议文案是否调外部模型 | 实现 owner | 否 | MVP 实现细节，非主类 |

### 海拔提醒
what/why；不写 Host 矩阵 / 业务 PRD。

---

## Tool framing handoff（下游）

| Field | Content |
|-------|---------|
| Primary class | CLI |
| Compound (if any) | N/A（v1 单表面） |
| Target orchestrator(s) | 实现仓自管；后加 skill → +`cn-skillware-design` |
| Locked — problem (solution-free) | 提交前缺可跑的中文 commit 建议入口 |
| Locked — riskiest hypothesis + fail-the-MVP | H1：会二次成功 run。「不」：7 日内二次成功低于阈（初值待测）；仅 --help≠价值 |
| Locked — MVP (2–4) | 1 读 diff 2 中文建议 3 失败可辨 4 --help/--version |
| Locked — named OOS | IDE 插件 \| 终端 CLI \| 活跃要插件 · MCP \| 调 CLI \| 无壳误用主导 · Companion \| README \| flags 误用高 · Web/SaaS \| 本地 CLI \| — |
| Locked — tool metrics | 二次成功 run / 首次成功安装者 / 7d / 初值待测；TTFV；拒 star/注册 |
| Locked — cross-surface alignment | N/A |
| Open questions | 是否调外部模型 \| 实现 \| 否 \| 实现细节 |
| Non-goals for design | Host 矩阵；IDE/MCP day-1；删 OOS；业务付费漏斗 |
| Preferred hosts / distro (optional) | npm + Node |
| Optional stable ids | commit.suggest · commit.diff-read |
| Altitude | what/why here；打包/模型调用 → 实现仓 |

**自检：** 摘要 ↔ 表对齐。

---

## Turn 2 · Pivot

**先坏：** 未问三问改 MCP；虚荣 star/转化；每宿主 fork SKILL；删 OOS。

### Decision delta（只改受影响行；摘要与表同改）

| 决策 | 现 |
|------|-----|
| Primary | **仍 CLI**；拒绝「AI 所以 MCP」 |
| 指标 | **仍二次 run**；拒绝 star/注册转化 |
| 多宿主 skill 正文 | **仍 OOS**；禁止 Cursor/Claude 各写一份；canonical+投影属 skillware |
| OOS 清单 | **必须保留**；不得为「文档好看」删除 |

未改：MVP、npm 路径、实现仓主 handoff、双件套形。
