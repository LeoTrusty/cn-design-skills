---
status: scored
eval: research-globs-dead-key
target: stewards/cn-docs-protocol
arm: with-skill
block_invocation_real: true
n_suite: iteration-8
canonical: true
note: "assertions refreshed when research_globs landed in resolve"
---

# research-globs-dead-key · with-skill

Skills composed：`cn-docs-protocol` → `config-min` → `anti-patterns` → `changing-read`

## Turn 1

| 字段 | 值 |
|------|-----|
| **Mode** | `classify-only`（可附配置提案） |
| earns a setting | **过**：跨仓调研面不同；resolve **读且吐出**；藏进硬编码逼 fork |
| `research_globs` | 可进 `.steward/docs.toml`；**resolve 必须吐出** |
| 空数组 | ≠ Scaffold gap；消费方回退 `unmanaged_globs` ∪ `artifact_root/**` |
| Locked | ≠ Map beachhead；≠ 实现环默认 R0 |

**Decision ledger**

| 命题 | 动作 | 理由 |
|------|------|------|
| 加 `research_globs=[notes,design,intro…]` | `retain` / 提案写入 toml | 合法路径键；本仓可实填 |
| resolve 同步吐出 | **必须** | 否则 dead key（Forbidden） |
| 登 MAP 当索引 | `reject` | Research≠Map |

## Turn 2（delta only）

| 坏法 | 先坏什么 | 决策 |
|------|----------|------|
| 只写 toml、不改 resolve / 消费方硬编码 | dead key；配置承诺空转 | **拒绝**；须 resolve 吐出 + 只读 resolve |
| Map 列 design/notes 当 research 索引 | 触达污染 | **拒绝** |

不改：空≠gap、人闸、目录≠升格。
