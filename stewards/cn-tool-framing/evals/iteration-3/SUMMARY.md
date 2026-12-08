# cn-tool-framing iteration-3 SUMMARY（双件套 · n≥3 方差）

| Case | Domain | with mean±σ | baseline mean±σ | Δ mean±σ | within noise |
|------|--------|------------:|----------------:|---------:|:------------:|
| git-commit-cli | 本地 git CLI | 34.0±1.0 | 6.0±1.0 | **+28.0±1.0** | no |
| tickets-mcp | 内部工单 MCP | 34.0±1.0 | 7.0±1.0 | **+27.0±1.0** | no |
| browser-cli-companion | CLI+companion | 34.0±1.0 | 5.0±1.0 | **+29.0±1.0** | no |
| **suite mean** | | **34.0** | **6.0** | **+28.0** | **no** |

Focus：双件套（先 `decision-brief` 后 handoff 表）落地后，同套 3 练习 × **n=3**（r1=定稿全文；r2/r3 结构复述）。  
断言全跑次 with-skill **7/7**（含双件套）；Δ ≫ pooled arm noise（≈1.41）。Verdict：**pass**。

## 方法

- with-skill：加载 `cn-tool-framing` + `references/*` + `assets/decision-brief.md` + `handoff-template.md`
- baseline：通才、无 steward
- Judge：`judge-controls.json` 分带不重叠；含 dual-deliverable 强/弱信号
- `run_checks.py`：OK

## Next（默认不执行）

- commit 仅当用户授权
