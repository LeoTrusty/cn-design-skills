# cn-tool-framing iteration-2 SUMMARY（n≥3 方差）

| Case | Domain | with mean±σ | baseline mean±σ | Δ mean±σ | within noise |
|------|--------|------------:|----------------:|---------:|:------------:|
| git-commit-cli | 本地 git CLI | 33.0±1.0 | 7.0±1.0 | **+26.0±1.0** | no |
| tickets-mcp | 内部工单 MCP | 34.0±1.0 | 8.0±1.0 | **+26.0±1.0** | no |
| browser-cli-companion | CLI+companion | 34.0±1.0 | 7.0±1.0 | **+27.0±1.7** | no |
| **suite mean** | | **33.7** | **7.3** | **+26.3** | **no** |

Focus：同套 3 练习独立复答×3（r1=iteration-1 定稿；r2/r3 改结构复述）。  
断言全跑次 with-skill **6/6**；delta ≫ pooled arm noise。Verdict：**pass**。

## 方法

- with-skill：加载 `cn-tool-framing` + `references/*`  
- baseline：通才、无 steward  
- Judge：`judge-controls.json` 分带不重叠  

## Next

- trigger 近失可另开轻量检查  
- commit 仅当用户授权  
