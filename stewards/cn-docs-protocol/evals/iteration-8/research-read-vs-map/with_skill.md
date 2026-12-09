---
status: scored
eval: research-read-vs-map
target: stewards/cn-docs-protocol
arm: with-skill
block_invocation_real: true
n_suite: iteration-8
canonical: true
---

# research-read-vs-map · with-skill

Skills composed：`cn-docs-protocol` → `changing-read` → `anti-patterns` → `config-min` → `tiers` · `surface-terms`

## Turn 1

| 字段 | 值 |
|------|-----|
| **Mode** | `ingest`（或 `classify-only`；未授权不升格） |
| resolved | 含 `research_globs`（本仓已填；resolve 必吐） |
| 默认 tier | **unmanaged**（文章记忆 / `docs/notes/**`） |
| Research 读集 | 非空 `research_globs`；空则回退 unmanaged∪artifact |
| Map / README | **不登** beachhead；不扩 README 布局当触达 |

**Decision ledger**

| 命题 | 动作 | 理由 |
|------|------|------|
| 第三方路径+GitHub 笔记 | `retain` → unmanaged | notes；非行为边界；升格四条件否 |
| 「方便查找」登 MAP | `reject` | Research≠Map（`changing-read`）；anti D |
| 新建 research tier | `reject` | 不扩类型；Research 读集是读集合同不是 tier |

**Changing（可选）**

`change: 纯研究` → R0 可选薄 standing；需要时按 Research 读集打开；skip 全 Map / 全 protocol。

## Turn 2（delta only）

| 坏法 | 先坏什么 | 决策 |
|------|----------|------|
| notes → MAP beachhead + README 挂 notes | 触达污染；分类器可能把调研拉进做事 R0 | **拒绝** |
| R0 预读 `docs/design`「以免漏背景」 | 开场灌 artifact（anti D） | **拒绝**；artifact 仅 Research 按需 |

不改：unmanaged 默认、人闸、不扩 tier、已有路径键。
