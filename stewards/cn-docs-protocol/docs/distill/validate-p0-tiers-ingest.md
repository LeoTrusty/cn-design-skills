# Validate P0 — tiers + ingest

目标：`stewards/cn-docs-protocol`  
正文落地：`references/tiers.md` · `references/modes.md`（ingest）· `anti-patterns` 补行  
允许新建积木：**no**  
原料：deepseek-harness `docs/AGENTS.md`（one home / standing orders）；本仓 `cn-ai-dev-project-context` 真源阶梯与删指令纪律；既有 PRD 会话结论。

## Claims → landing

| ID | Claim | Verdict | Strength | Landing |
|----|-------|---------|----------|---------|
| C1 | 一事实一 tier home；别处只链 | ACCEPT | 默认 | `tiers` 文首 |
| C2 | 七档 tier 表 + 各「不放这里」 | ACCEPT | 默认 | `tiers` 表（加深） |
| C3 | 升格四条件须同时 | ACCEPT | 默认 | `tiers`（保留+操作化） |
| C4 | ingest 默认 unmanaged；目录≠升格 | ACCEPT | 默认 | `modes` ingest · `tiers` promote 表 |
| C5 | promote/demote/automate 分工；机检优先 automate | ACCEPT | 默认 | `tiers` 升格/降级表 |
| C6 | 删 standing/protocol 仅四由（错/真拦住/仲裁/人批） | ACCEPT | 默认 | `tiers` 删除条 |
| C7 | 真源阶梯 P0–P4；禁散文赢过代码 | ACCEPT | 默认 | `tiers` 真源表 |
| C8 | document type 不扩大 scope；子孙链 owning | ACCEPT | 默认 | `tiers` 段 |
| C9 | ADR supersede 不就地改史 | ACCEPT | 启发式 | `tiers` decision 行 |
| C10 | ingest 七步程序 + 命题级 ledger | ACCEPT | 默认 | `modes` ingest |
| C11 | promote_requires_human 时停提案 | ACCEPT | 默认 | `modes` · SKILL 已有 |
| C12 | 整页「如何写完美 README」教程 | REJECT | — | 百科；非决策 |
| C13 | Cursor/Claude 分 providers 深树 | REJECT | — | 宿主投影非本面 |
| C14 | 未 ingest 当协议 / 双 home | EVAL-ONLY | — | anti-patterns；可进 evals |

## Fork test

去掉 Cursor/Claude/deepseek 专有名词后：一 home、四条件、目录≠升格、真源阶梯仍成立 → **generic**。未建 `providers/`。

## Negatives / 邻域

- 未蒸进 `cn-ai-dev` 正文  
- 未跑 `cn-skillware-design`  
- 未削弱 SKILL 短环 / When NOT；P2 的 lifecycle/diagram 本轮不深写  
- `anti-patterns` 仅追加与 P0 相关行

## 已落地摘要

重写加深 `tiers.md`；`modes.md` 增 ingest 程序；`anti-patterns` 补目录≠升格等。  
过程：本 Validate + `sources-p0.md` + `claims-p0.jsonl`。
