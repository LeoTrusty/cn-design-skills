# Checkers（Tier1 机检 · Determinism）

对齐 skillware「能机检则脚本否决」；**本 steward 不**装全量产品壳。LLM 出 ledger；脚本否决假完成。

## Determinism 表（默认）

| Done claim | Observable | Veto |
|------------|------------|------|
| resolve OK / 无 scaffold gap | `.steward/docs.toml` 或显式 `--allow-defaults`；无空目录冒充 | `scripts/resolve_docs_config.py` |
| scaffold done | toml + standing + Map + Status + READ-MAP + 根目录存在 | `scripts/check_scaffold_p0.py` |
| optimize done | standing / protocol 行数 ≤ 预算 | `scripts/verify_doc_budgets.py` |
| promote done | 人确认（`promote_requires_human`） | 人闸；脚本禁静默 `false` 默认 |
| 目录≠升格 | protocol 下 md 仅警告，不自动升格 | checker 警告 + ledger |

红 → **不得**标对应 mode done。exit 2 = usage，不当软通过。

## 结构阶梯

1. 路径存在  
2. toml 键 / Forbidden  
3. 行数预算  
4. （启发式）双 home / Map 旅游 — 后续可加  
5. 「该不该升 protocol」→ 人 / Tier3 evals，不塞正则  

## 与短环

`resolve` 后跑 scaffold-gap；`optimize` 收尾跑 budgets。详见 `SKILL.md` · `scripts/README.md`。
