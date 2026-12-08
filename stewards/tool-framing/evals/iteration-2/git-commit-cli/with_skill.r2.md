---
status: scored
eval: git-commit-cli
arm: with-skill
run: 2
block_invocation_real: true
---

# git-commit-cli · with-skill r2（结构复述）

Provenance：`cn-tool-framing` / `surface-classes` / `cut-heuristics` / `metrics-tool` / `handoff-targets`

## Turn 1

**三问：** 调用方=终端开发者或壳 Agent；工作流构建期已知（diff→文案）；成功=命令对仓库产出建议且 exit 可辨。  
**Primary：CLI。** 复合 N/A。

**MVP：** ①读 diff ②中文建议（可 `--json`）③空 diff/非 git 非 0 ④`--help`。  
**OOS：** IDE 插件 · MCP · companion skill · Web — 各含变通+重开触发。  
**路径：** npm+Node 可跑 CLI。

**指标：** Outcome=7 日二次成功 run（分子/分母，初值待测）；Leading=TTFV；Guardrail=假成功 exit0。拒 star/注册转化。  
**「不」：** 无二次成功 → wedge 错。  
**Handoff：** 实现仓自管（无 Agent 表面）；Altitude=what/why。

## Turn 2 delta

拒：未三问改 MCP；star/转化；每宿主 fork SKILL；删 OOS。  
**不变：** Primary=CLI；二次 run；OOS 保留。只改受影响行。
