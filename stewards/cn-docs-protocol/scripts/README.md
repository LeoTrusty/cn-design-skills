# Docs protocol Tier1 checkers

机检目标仓受管 docs 结构/预算。**红 = 未通过**；不得标对应 mode done。

| 脚本 | 否决的完成声称 | 退出码 |
|------|----------------|--------|
| `resolve_docs_config.py` | resolve OK / 无 scaffold gap | 0 OK · 1 gap · 2 usage |
| `check_scaffold_p0.py` | scaffold done | 0 OK · 1 缺 P0 · 2 usage |
| `verify_doc_budgets.py` | optimize done | 0 OK · 1 超预算 · 2 usage |

```bash
# 在目标仓根：
python3 stewards/cn-docs-protocol/scripts/resolve_docs_config.py --repo .
python3 stewards/cn-docs-protocol/scripts/check_scaffold_p0.py --repo .
python3 stewards/cn-docs-protocol/scripts/verify_doc_budgets.py --repo .
```

政策：`../references/config-min.md` · `budgets.md` · steward `SKILL.md` Determinism。  
不替代 Tier3 行为 evals（`../evals/`）。
