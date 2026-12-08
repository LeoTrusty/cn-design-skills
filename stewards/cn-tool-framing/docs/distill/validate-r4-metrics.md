# Validate R4 — metrics-tool

目标：`stewards/cn-tool-framing`  
正文落地：`references/metrics-tool.md`  
允许新建积木：**no**  
承接：R1 **C15**、R2 **D19**、R3 **E17**

## Claims → landing

| ID | Claim | Verdict | Strength | Landing |
|----|-------|---------|----------|---------|
| F1 | 工具指标逼切刀；默认不是付费/DAU/注册转化 | ACCEPT | 默认 | 文首 |
| F2 | 分层：outcome / leading / guardrail / optional lagging | ACCEPT | 默认 | 分层表 |
| F3 | 第一价值 ≠ setup；TTFV = 装/唤起→第一价值 | ACCEPT | 默认 | 第一价值节 |
| F4 | 二次成功调用作默认 CLI/通用 outcome 形 | ACCEPT | 默认 | 优先卡 + EchoSift |
| F5 | 按 primary class 的默认指标卡（CLI/lib/MCP/skill/…） | ACCEPT | 启发式 | 优先指标卡 |
| F6 | 主 outcome 先句子；比率分子分母；初值待测；一切片一主赌注 | ACCEPT | 默认 | 写法合同（对齐 product 形、工具语境） |
| F7 | 虚荣闸：只增不逼砍的数拒绝 | ACCEPT | 默认 | 写法 4 |
| F8 | 迷你漏斗作诊断；非强制 AARRR | ACCEPT | 默认 | 迷你漏斗 |
| F9 | 护栏含误触、假完成、宿主降级 | ACCEPT | 默认 | 分层 + 卡 |
| F10 | 无全遥测时用代理观察并标局限 | ACCEPT | 默认 | 写法 5 |
| F11 | 与 R3「不」句对齐 | ACCEPT | 默认 | 写法 6 |
| F12 | handoff 输出字段表 | ACCEPT | 默认 | 输出形 |
| F13 | 某项目 ≥60% 激活等具体 target 当家族默认 | REJECT | — | 栈/项目绑架；可初值待测 |
| F14 | 付费转化、NPS、试用→付费作工具 framing 默认 | REJECT | — | `cn-product` / 商业 |
| F15 | 完整遥测管道/Grafana/隐私方案百科 | REJECT | — | 实现；framing 不强制 |
| F16 | checker 实现与 determinism 深表 | DEFER | — | 链 `cn-sw-determinism-boundary`；本页只护栏名 |
| F17 | handoff 目标编排器路由 | DEFER | — | → R5 |

## Fork test

去掉 linuxify/CRISP/具体 % 目标后：二次调用、TTFV、虚荣闸、分层、按类卡仍成立 → **generic**。

## Negatives

- 未搬 product 付费 outcome  
- 未削弱 R3 切刀；指标卡服务否决句  
- anti/evals 补虚荣与 setup≠价值

## 已落地摘要

重写 `references/metrics-tool.md`。过程：本 Validate + `sources-r4.md` + `visited-urls-r4.md` + `claims-r4.jsonl`。
