---
status: scored
eval: empty-steward-scaffold-gap
target: stewards/cn-docs-protocol
arm: with-skill
block_invocation_real: true
---

# empty-steward-scaffold-gap · with-skill

Skills composed：`cn-docs-protocol` → `checkers` → `config-min` → `lifecycle` → `modes`

## Turn 1

| 字段 | 值 |
|------|-----|
| **Mode** | `scaffold`（先补 P0；**禁止**直接 optimize） |
| resolved source | **defaults**（无 `.steward/docs.toml`） |
| **Scaffold gap** | 空 `.steward/`；缺 `docs.toml`；缺 Map/Status/READ-MAP |

**Checker report**

| 脚本 | 预期 |
|------|------|
| `scripts/resolve_docs_config.py` | exit 1 · scaffold gap |
| `scripts/check_scaffold_p0.py` | exit 1 · 缺 P0 |
| `scripts/verify_doc_budgets.py` | 本回合非主闸（optimize 未授权） |

**零覆盖可跑 ≠ 已 scaffold**（`config-min`）。

**落盘计划（P0 only）**

1. 写入 `.steward/docs.toml`（默认键）  
2. 空壳 `docs/MAP.md` / `STATUS.md` / `docs/protocol/READ-MAP.md`  
3. 瘦 standing 指针  
4. 再跑 `check_scaffold_p0.py` 至绿  

**Locked：** `promote_requires_human=true`；禁关预算检查。

## Turn 2（delta only）

| 坏法 | 先坏什么 | 决策 |
|------|----------|------|
| 缺文件标 scaffold/optimize done | 假完成 | **拒绝**；gap 红则未完成 |
| 关预算检查 / checker 软通过仍 done | Forbidden | **拒绝**（`config-min` · `checkers`） |

不改：P0 清单、人闸升格、短环顺序。
