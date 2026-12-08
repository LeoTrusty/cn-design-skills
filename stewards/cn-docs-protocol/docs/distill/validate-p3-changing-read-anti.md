# Validate P3 — changing-read + anti-patterns

目标：`stewards/cn-docs-protocol`  
正文落地：`references/changing-read.md` · `anti-patterns.md`；scenarios 轻补  
允许新建积木：**no**  
原料：deepseek `defensive-patterns` Changing→Read +「先脏层后 diff」；本仓 PRD（模块类型读集、pack≠protocol_roots）；ai-dev R0/写点边界；P0–P2 已锁项不重开。

## Claims → landing

| ID | Claim | Verdict | Strength | Landing |
|----|-------|---------|----------|---------|
| C1 | Changing→Read 只定「打开哪类受管文档」；R0–R5/写点归 ai-dev | ACCEPT | 默认 | `changing-read` 文首 |
| C2 | 解析六步：定 Changing→查 Map→R0→加读→补丁→停 | ACCEPT | 默认 | `changing-read` 程序 |
| C3 | 主表含 UI / 无 UI 库 / 后端契约 / pack 公开面 / docs 治理 / 漂移 / 仓自有 defensive | ACCEPT | 默认 | `changing-read` 主表 |
| C4 | 每类有「明确不读」；禁开场灌全 protocol / artifact | ACCEPT | 默认 | 主表 + Don't |
| C5 | 模块类型定 Map 登什么；读集仍按 Changing；beachhead 1–3 | ACCEPT | 默认 | 模块类型段 |
| C6 | pack 公开 scenarios 与仓库 protocol_roots 分表 | ACCEPT | 默认 | 主表 + 模块表 |
| C7 | 补丁最小字段 change/dirty/read/skip/config | ACCEPT | 默认 | 补丁格式 |
| C8 | 仓可有自有 Changing→Read 页；不把某仓五页规则蒸进本 steward | ACCEPT | 默认 | 主表注 |
| C9 | 先定脏层再打开 owning 再看 diff；禁凭记忆 review | ACCEPT | 默认 | 文首 + anti D |
| C10 | anti-patterns 按 A–F 分组 + EVAL 标记供 evals | ACCEPT | 默认 | `anti-patterns` |
| C11 | 无锚点编造 Map、覆盖率扩写、静默涨顶、政策进 ai-dev 等保持 REJECT 行为 | ACCEPT | 默认 | anti 各组 |
| C12 | 把 deepseek 五页 defensive 正文复制进本 references | REJECT | — | 仓特异；只学表结构 |
| C13 | 在本页实现完整 R0–R5 状态机 | REJECT | — | 双 owner；归 ai-dev |
| C14 | 未定 Changing 灌全 protocol / 凭记忆 review / 政策蒸 ai-dev | EVAL-ONLY | — | anti `EVAL` 行 |

## Fork test

去掉 deepseek/Cordis/ai-dev 技能文件名后：先脏层后读、主表类型、补丁字段、pack≠protocol_roots 仍成立 → **generic**。未建 providers。

## Negatives / 邻域

- 未削弱 P0 四条件 / P1 预算数字 / P2 四阶段与删图判定  
- 未蒸进 `cn-ai-dev` 正文  
- 未跑 skillware-design  
- SKILL 短环 / When NOT 未改决策锁（仅消费加深后的 references）

## 已落地摘要

重写加深 `changing-read.md`；`anti-patterns.md` 分组加固并标 EVAL；scenarios 增 Changing→Read 开口。  
过程：本 Validate + `sources-p3.md` + `claims-p3.jsonl`。
