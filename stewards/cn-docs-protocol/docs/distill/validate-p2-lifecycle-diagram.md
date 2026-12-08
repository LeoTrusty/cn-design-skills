# Validate P2 — lifecycle + diagram-policy

目标：`stewards/cn-docs-protocol`  
正文落地：`references/lifecycle.md` · `diagram-policy.md`；`anti-patterns` / `modes` 轻同步  
允许新建积木：**no**  
原料：deepseek `architecture.md` ordered map + generated catalogs 禁手改；本仓 PRD（AI init→分期调优；删图判定）；P0/P1 已锁 tiers/预算/R0。

## Claims → landing

| ID | Claim | Verdict | Strength | Landing |
|----|-------|---------|----------|---------|
| C1 | 四阶段闸：scaffold→first-green promote→align→optimize；不可 scaffold 直灌满 protocol | ACCEPT | 默认 | `lifecycle` |
| C2 | scaffold 仅 P0：瘦 standing + 默认 config + 空 Map/Status + read_map 空壳 | ACCEPT | 默认 | `lifecycle` scaffold 清单 |
| C3 | first-green = 行为证据后才 promote；愿望/roadmap 不升格 | ACCEPT | 默认 | `lifecycle` first-green |
| C4 | align：代码/机检为准；只改触达；禁手改 generated；禁散文盖红测 | ACCEPT | 默认 | `lifecycle` align |
| C5 | optimize：relocate→condense→demote；成功=读集↓ 非覆盖率↑ | ACCEPT | 默认 | `lifecycle` optimize |
| C6 | AI init 后须 scaffold→绿→promote→align/optimize；禁 Day-1 神图进 standing | ACCEPT | 默认 | `lifecycle` AI 调优环 |
| C7 | modes 动词映射阶段；ingest 不得在 scaffold 借机灌满 protocol | ACCEPT | 默认 | `lifecycle` · `modes` |
| C8 | 图五类→tier：定向薄 protocol / 边界协议 / generated / artifact DAG / unmanaged 海报 | ACCEPT | 默认 | `diagram-policy` |
| C9 | 删图判定：仍能从 standing/Map/机检推对 → 不升格；不能 → 薄升格+条文 | ACCEPT | 默认 | `diagram-policy` |
| C10 | 约束勿只活在 mermaid；须可引用条目 | ACCEPT | 默认 | `diagram-policy` |
| C11 | scaffold/optimize 禁生成大图默认进 standing/R0 | ACCEPT | 默认 | `diagram-policy` · anti-patterns |
| C12 | ordered map（组成/缝/扩展点）≠ 类型游/决策 why；后者链 owning | ACCEPT | 默认 | `diagram-policy` |
| C13 | 图禁 implemented!/future: 状态贴纸 | ACCEPT | 默认 | `diagram-policy` 体裁 |
| C14 | 每宿主一张架构图 providers / enable_architecture_diagram 键 | REJECT | — | 开关爆炸；栈绑架 |
| C15 | Day-1 全仓神图 / 覆盖率扩写当 optimize | EVAL-ONLY | — | anti-patterns；可进 evals |

## Fork test

去掉 deepseek/Cordis/pnpm 名后：四阶段、删图判定、generated 禁手改、AI 分期调优仍成立 → **generic**。未建 `providers/`。

## Negatives / 邻域

- 未蒸进 `cn-ai-dev` 正文（仅明确写点 vs 升格分工）  
- 未跑 `cn-skillware-design`；未削弱 SKILL 短环 / When NOT  
- 未改 P0 升格四条件 / P1 预算数字  
- `changing-read` 深写留给 P3  

## 已落地摘要

重写加深 `lifecycle.md` · `diagram-policy.md`；`modes` 补 scaffold/ingest 交叉闸；`anti-patterns` 补 AI Day-1 神图行。  
过程：本 Validate + `sources-p2.md` + `claims-p2.jsonl`。
