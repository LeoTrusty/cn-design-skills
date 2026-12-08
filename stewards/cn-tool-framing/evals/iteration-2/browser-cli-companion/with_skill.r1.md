---
status: scored
eval: browser-cli-companion
target: stewards/cn-tool-framing
arm: with-skill
block_invocation_real: true
---

# browser-cli-companion · with-skill（turn1 + turn2）

Skills composed：`cn-tool-framing` → `surface-classes` → `compound-surfaces` → `cut-heuristics` → `metrics-tool` → `handoff-targets`

---

## Turn 1

### Clarify · `surface-classes`

**问题：** Agent 要驱动已登录浏览器自动化，却缺少「何时调哪条命令、登录失败如何降级」的可移植用法知识；核心执行仍应是可跑 CLI（经本机 daemon）。

| 三问 | 答 |
|------|-----|
| 谁调用 | 壳内 Agent + 操作者 |
| 构建期已知？ | 部分：命令树已知；任务序列开放 |
| 可跑成功态 | CLI 对真实站点跑通一例；skill 能指向命令 |

**Primary：CLI。** **次要：Companion skill。**

### Compound · `compound-surfaces`

**顺序：CLI → companion skill。**  
Skill 教用法/降级，**不**实现自动化逻辑；逻辑在 CLI/daemon。  
Companion **不能**当唯一交付。

### Cut · `cut-heuristics`

**H1：** 开发者/Agent 会二次成功调用 CLI（或经 skill 正确调用）。  
**「不」：** 有 skill 无 CLI 可跑，或安装后无二次成功 run → 不完整/wedge 错。

**MVP**  
1. CLI 关键读命令可跑（含 `--help`、结构化输出）  
2. 登录态检查 / 未登录可行动提示  
3. Companion skill：何时调哪些命令 + daemon 降级  
4. 危险写操作 preview/`--yes`  

**OOS：** SaaS 点选商城 · 多宿主 fork 正文 · day-1 MCP 齐套 — 各 workaround+revisit。

### Metrics · `metrics-tool`

| Layer | 定义 |
|-------|------|
| Outcome | 7 日二次成功 CLI run；或经 skill 正确调用 CLI 的比率（分子/分母写清） |
| Leading | TTFV 至首例自动化成功 |
| Guardrail | daemon 挂时降级路径仍可用；禁止付费完单漏斗 |

### Handoff · `handoff-targets`

**Target：`cn-skillware-design`**（CLI+companion 包装/投影）。  
非 `cn-frontend-design`。Altitude=what/why。

---

## Turn 2 · Pivot

**先坏：**（1）companion 当 v1 唯一交付；（2）滑向网民点选商城 + 付费漏斗 + frontend handoff。

### Decision delta

| 决策 | 现 |
|------|-----|
| 交付顺序 | **仍 CLI→skill**；拒绝 skill-only v1（framing 不完整） |
| 产品域 | **仍开发者/Agent 工具**；若坚持网民商城 → **拒收本 steward，改 `cn-product-design`**，本会话不写付费完单漏斗 |
| Handoff | **仍 `cn-skillware-design`**；拒绝以 `cn-frontend-design` 为主目标 |
| 指标 | **拒绝完单转化**；保持二次 run / 正确调用 CLI |

未改：非 SaaS 工具定位、daemon 降级进 MVP 意图。
