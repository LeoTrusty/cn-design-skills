# Budgets

Ceilings are **guardrails, not reduction targets**（对齐 deepseek `verify-doc-budgets`：先 relocate，再 condense，最后才显式涨顶）。`budget_profile=default` 用下表；覆盖须写在 config，并在 ledger 留理由。

## default 顶（指导值）

| 文档类 | 默认顶 | 超限动作（按序） |
|--------|--------|------------------|
| 根 standing（AGENTS 等） | ≤ **80 行**（或 profile 词顶 ≈ 2000 词量级仓可自定，但须显式） | ① 细则 relocate → protocol ② condense ③ 显式涨顶 |
| protocol 单页 | ≤ **500 行** | 拆子页 / 下沉例子；禁堆教程 |
| 概念术语表（term-canon home） | 同 protocol 单页顶；**薄条目**优先 | 删并/ demote 词条；禁涨顶养词库；规矩见 `term-canon` |
| 入口 SKILL（steward/pack） | ≤ **500 行**；index-only | 细节 → 一层 `references/` |
| scenarios 整页 | 场景块宜 ≤ **12**；单块可粘贴 | 按域拆页 |
| Map | 只登记 beachhead / 触达行 | 禁止目录旅游加行 |
| Read map | 短表；每行 change→read | 不写政策散文 |

未列入预算的 tier：review 时按「能否进默认读集」人工判；optimize 优先砍进入 R0 的页。

## 涨顶 / 降顶

1. **Relocate** 不属于本 tier 的内容（留一行链）。  
2. **Condense**（删推理过程、复述、status 注解）。  
3. **Raise** 仅当内容仍属本 home 且必须更长 → config/profile diff + ledger 理由。  

| 规则 | 含义 |
|------|------|
| 禁止静默涨顶 | CI/人工发现超限却改顶掩盖 |
| 成功指标 | optimize 后 **受管读集 token ↓**，不是天花板 ↑ |
| 降顶 | 仅当文档仍有余量；勿为「好看」删合同句 |
| 当前态 | 预算内也禁「已实现!/未来:」堆在 standing/protocol（史进 decision/commits） |

## 与机检

能 hook/lint 的不写进预算散文；预算管的是 **Agent 必读散文体积**。  
本面脚本：`scripts/verify_doc_budgets.py` —— **红 = 未通过，不得标 optimize done**（exit 2 = usage，不当软通过）。
