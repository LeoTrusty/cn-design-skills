# Validate P1 — config-min + budgets + progressive-disclosure

目标：`stewards/cn-docs-protocol`  
正文落地：`references/config-min.md` · `budgets.md` · `progressive-disclosure.md` · example toml · anti-patterns  
允许新建积木：**no**  
原料：deepseek `verify-doc-budgets` / relocate→condense→raise；`cn-sw-config-overlay`「键即承诺 / Forbidden / 零覆盖可跑」思路（不复制壳定稿）；PRD 最小路径集。

## Claims → landing

| ID | Claim | Verdict | Strength | Landing |
|----|-------|---------|----------|---------|
| C1 | 最小路径键表 + protocol_roots 为候选区 | ACCEPT | 默认 | `config-min` |
| C2 | review_root 标量主根；多根须声明主根 | ACCEPT | 默认 | `config-min` |
| C3 | earns a setting 三问；禁身份字段 customize | ACCEPT | 默认 | `config-min` |
| C4 | Forbidden：关预算、默认关人闸、generated 可手改、绕过四条件 | ACCEPT | 默认 | `config-min` |
| C5 | 一份 resolve；defaults←project←user；零覆盖可跑；dead key 缺陷 | ACCEPT | 默认 | `config-min` |
| C6 | 数组默认替换非静默 append | ACCEPT | 启发式 | `config-min` Resolve |
| C7 | 预算先 relocate→condense→显式涨顶；禁静默涨顶 | ACCEPT | 默认 | `budgets` |
| C8 | default 顶：standing≤80 行、protocol/SKILL≤500、scenarios 块≤12 | ACCEPT | 默认 | `budgets` 表 |
| C9 | 成功指标 = 受管读集 token↓ | ACCEPT | 默认 | `budgets` |
| C10 | 当前态禁「已实现!/未来:」堆 standing/protocol | ACCEPT | 默认 | `budgets` |
| C11 | R0 默认只 standing+触达 Map；protocol 按 Changing 命中 | ACCEPT | 默认 | `progressive-disclosure` |
| C12 | 一层 references；禁 enable_progressive 布尔配置 | ACCEPT | 默认 | `progressive-disclosure` |
| C13 | 每宿主一份预算 providers | REJECT | — | 栈绑架 |
| C14 | 把 TypeDoc 全文生成政策写成配置键 | REJECT | — | 非最小集；generated 政策另轮 |
| C15 | 静默涨顶 / 开场灌 artifact | EVAL-ONLY | — | anti-patterns |

## Fork test

去掉 deepseek/pnpm 工具名后：resolve、Forbidden、涨顶三步、R0 披露仍成立 → **generic**。

## Negatives / 邻域

- 未把 config overlay 做成 skillware 全套 Surface/Host  
- 未改 lifecycle/diagram（P2）决策锁  
- example `assets/docs.toml.example` 与 `review_root` 标量对齐  

## 已落地摘要

加深 `config-min` / `budgets` / `progressive-disclosure`；更新 example toml；anti-patterns 补涨顶/R0。  
过程：本 Validate + `sources-p1.md` + `claims-p1.jsonl`。
