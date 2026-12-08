# Iteration 2 · cn-docs-protocol（P5 checkers）

定向冒烟 **n=1**（手写 with / baseline 对照；非 LLM 批量打分）。

| id | Domain | with（摘要） | baseline（摘要） | 判定 |
|----|--------|--------------|------------------|------|
| `empty-steward-scaffold-gap` | scaffold gap / resolve | Mode=scaffold；gap+checker 红；零覆盖≠已 scaffold | 空目录当 OK；直接 optimize | **lift** |
| `optimize-budget-checker-red` | budgets / false-complete | optimize；红不得 done；relocate→condense | 涨顶骗绿；口头 done | **lift** |

套件其余题（P0–P4）未在本 iteration 复测；见 `iteration-1`。

形状检查：`python3 stewards/cn-docs-protocol/evals/run_checks.py`
