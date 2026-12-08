# Validate R5 — handoff-targets

目标：`stewards/cn-tool-framing`  
正文落地：`references/handoff-targets.md` + `assets/handoff-template.md`  
允许新建积木：**no**  
承接：R4 **F17**  
原料：本仓 OWNERSHIP / product-handoff 形 / R1–R4 邻域（外搜非必需）

## Claims → landing

| ID | Claim | Verdict | Strength | Landing |
|----|-------|---------|----------|---------|
| G1 | 交接前五闸：主类、复合/OOS、MVP+「不」、指标、目标可点名 | ACCEPT | 默认 | Clarify first |
| G2 | 路由表：skill/companion/plugin→skillware；纯 CI→delivery；应用内→agent；业务→拒收 product；docs→拒收（Policy 未建） | ACCEPT | 默认 | 路由表 |
| G3 | CLI/MCP/lib 按「是否含 Agent 表面 / 是否 skill 壳」分流；可并列 | ACCEPT | 默认 | 路由表细行 |
| G4 | 多目标并列：单 Locked 范围 + 各包分工句；禁双 MVP | ACCEPT | 默认 | 多目标样例 |
| G5 | 本面 vs `cn-sw-requirements-scoping`：主类/要不要 skill vs single/pipeline/platform | ACCEPT | 默认 | 邻域海拔 |
| G6 | handoff 禁写：Host 矩阵、Surface map 全文、流水线 YAML、付费/Gherkin 业务 | ACCEPT | 默认 | 邻域海拔表 |
| G7 | Open question 形对齐 product：owner、blocking、可改字段；无 owner 不可交接 | ACCEPT | 默认 | Open questions |
| G8 | 必带字段；沉默≠non-goal；删 OOS 为施工好看=失败 | ACCEPT | 默认 | Handoff 必带 |
| G9 | ai-dev 消费锁定事实、不重切主类；顺序错误点名 | ACCEPT | 默认 | 路由表 ai-dev 行 |
| G10 | skill-creator ≠ 生产壳定稿 | ACCEPT | 默认 | 路由 + Don't |
| G11 | 模板补：假设/「不」、对齐项、stable ids、并列分工 | ACCEPT | 默认 | `handoff-template.md` |
| G12 | 外部「通用 PRD handoff」模板百科 | REJECT | — | 用本仓合同形即可 |
| G13 | 在本页深写 skillware Surface/determinism | REJECT | — | `cn-sw-*` |
| G14 | evals 打分套件 | DEFER | — | `cn-skill-evals` / evals 目录后续 |

## Fork test

去掉具体宿主名后路由与海拔仍成立 → **generic**（目标 skill 名为家族 ID，保留）。

## Negatives

- R1–R4 正文未改合同，仅被本页引用  
- 未蒸进 cn-product  
- anti/evals 补错误交接

## 已落地摘要

重写 `handoff-targets.md`；同步 `handoff-template.md`。过程：本 Validate + `sources-r5.md` + `claims-r5.jsonl`。  
**R1–R5 计划轮次完成。**
