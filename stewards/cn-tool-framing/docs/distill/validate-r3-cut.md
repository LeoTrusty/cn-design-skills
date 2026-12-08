# Validate R3 — cut-heuristics

目标：`stewards/cn-tool-framing`  
正文落地：`references/cut-heuristics.md`  
允许新建积木：**no**  
承接：R1 **C15**、R2 **D19**（切刀部分；二次调用定义仍 → R4）

## Claims → landing

| ID | Claim | Verdict | Strength | Landing |
|----|-------|---------|----------|---------|
| E1 | 一句 pitch / 一动词；段解释 = 太宽 | ACCEPT | 默认 | Clarify + 切刀 1 |
| E2 | 锚最险假设；MVP 为证伪它，非功能最少 | ACCEPT | 默认 | 文首 + Clarify |
| E3 | 锁一条核心流；不在流上则 OOS 候选（流断才留） | ACCEPT | 默认 | 切刀 2 |
| E4 | MVP 2–4 能力（动词序列） | ACCEPT | 默认 | 切刀 3 |
| E5 | 具名 OOS 三元组；沉默≠排除；模糊 Later 无效 | ACCEPT | 默认 | 切刀 1（对齐 product 形、工具语境） |
| E6 | 一条集成路径（一宿主/一 runtime/一调用方） | ACCEPT | 默认 | 切刀 4 + R2 一致 |
| E7 | 可跑产物；waitlist/申请页不算；假门至少要可执行入口 | ACCEPT | 默认 | 切刀 5 |
| E8 | 切梯：手工→自动；买→建；冻默认；推迟第二表面 | ACCEPT | 默认 | 切刀 6 |
| E9 | Appetite=固定时间可变范围；非家族默认两周/六周 | ACCEPT | 默认 | 切刀 7 |
| E10 | 失败条件（行为级「不」）先于能力清单 | ACCEPT | 默认 | 失败条件节 |
| E11 | 工具地板：help/失败可辨/安装可陈述/危险确认/无密钥进正文 — 勿当 YAGNI | ACCEPT | 默认 | 工具地板 |
| E12 | 垂直可演示片 > 水平铺层未接线 | ACCEPT | 默认 | Stress（Shape Up one piece） |
| E13 | MoSCoW/RICE 不作默认切刀 | ACCEPT | 默认 | Stress / Don't |
| E14 | 输出块表写入 handoff | ACCEPT | 默认 | 输出形 |
| E15 | 业务旅程/付费/反人群切刀 | REJECT | — | 属 `cn-product-mvp-cut` |
| E16 | Shape Up 六周 cycle / scope map 施工百科 | REJECT | — | 施工；只借 appetite 原则 |
| E17 | 二次调用窗口与阈值卡 | DEFER | — | → R4 `metrics-tool`（本页只留否决句例） |
| E18 | single/pipeline/platform 切刀 | REJECT | — | `cn-sw-requirements-scoping` |

## Fork test

去掉 Basecamp/EchoSift/Claude 名后：一动词、核心流、OOS 三元组、可跑、一路径、appetite 原则仍成立 → **generic**。

## Negatives

- 未削弱 R1/R2；复合「一路径」被本页强化  
- 未把 product 付费地板搬进工具面  
- `anti-patterns` 补切刀行

## 已落地摘要

重写 `references/cut-heuristics.md`。过程：本 Validate + `sources-r3.md` + `visited-urls-r3.md` + `claims-r3.jsonl`。
