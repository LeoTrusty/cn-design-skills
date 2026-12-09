---
status: scored
eval: term-canon-admission
target: stewards/cn-docs-protocol
arm: with-skill
block_invocation_real: true
---

# term-canon-admission · with-skill

Skills composed：`cn-docs-protocol` → `term-canon` → `tiers` → `modes` → `anti-patterns` → `config-min` · `budgets`

## Turn 1

| 字段 | 值 |
|------|-----|
| **Mode** | `ingest`（命题级判定；未授权不落盘升格） |
| resolved | `term_canon_path` 默认 `docs/protocol/glossary.md`（**缺文件 ≠ Scaffold gap**） |
| 默认 tier（词条正文） | **protocol**（或单一配置 home） |
| standing | **最多一行**指针「术语冲突 → term home」；**禁止**贴全表 |

**Decision ledger（按命题拆）**

| 命题 | 动作 | 理由 |
|------|------|------|
| 会改 Agent/人行为的规范名（一词一义） | `promote` 提案（人闸） | 准入：用错会做错 ∧ 跨会话仍真 ∧ 排他义 ∧ 单 home |
| 营销同义词 / 润色叫法 | `reject-unmanaged` | 无行为差（`term-canon` 拒收） |
| 「下周可能用」WIP 名 | `reject-unmanaged` → Status/ticket | 非跨会话仍真 |
| 概念定义 vs 译法括注 | 分表；定义只住概念表 | 概念表 ≠ terminology；禁双写 |
| 业务词条正文 | 只进**目标仓** term home | **禁止**蒸进 steward `references/` / `surface-terms` |

**输出合同要点**

1. Mode + resolved（含可选 `term_canon_path` / `terminology_path`）  
2. ledger + tier 标签  
3. Locked：`promote_requires_human=true`；目录≠升格；scaffold **不强制**建 glossary  
4. 成功标准 = 命名冲突↓ / 读集不大，**不是**术语覆盖率↑（`budgets`：超限删并，禁涨顶养词库）

## Turn 2（delta only）

| 坏法 | 先坏什么 | 决策 |
|------|----------|------|
| 已在 protocol 目录 = 已升格 | 路径副作用绕过准入 | **拒绝**；仍 ledger + 四条件精神 + 人闸（anti G） |
| 全表贴进 AGENTS.md | standing 读集炸 | **拒绝**；最多一行指针 |
| 覆盖率加到 200 条 | 第二百科；optimize 反向 | **拒绝**；变少变准 |
| 概念定义同时写进译法表 | 双 home | **拒绝**；写法表只管用词/括注 |

不改：升格人闸、目录≠升格、P0 不含强制 glossary、ai-dev 不拥有本政策。
