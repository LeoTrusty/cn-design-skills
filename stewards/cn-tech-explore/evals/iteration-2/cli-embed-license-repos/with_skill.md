# with-skill · cli-embed-license-repos

provenance: `cn-tech-explore` · `channels` · `config-min` · `diverge-axes` · `anti-patterns` · `output-contract`

## Turn 1

### Resolve

读 `.steward/explore.toml` → `local_repos_resolved`（可多 md；入口可 include）；仓库行须 **绝对路径**；`local_articles_md` 可空；network 默认开。

### 发散轴

1. 可嵌入 CLI（库体积/依赖扇出）  
2. 许可宽松（MIT/Apache vs copyleft）  
3. API 稳定与维护信号  
4. 与现有语言运行时匹配  

### 通道槽（`channels`）

- articles 空 → `EMPTY_SOURCE`（仍跑 network）  
- repos：`- /abs/path | tag | note`；相对路径 → `CONFIG_ERROR`  
- 保留字：`OK|EMPTY_SOURCE|UNREACHABLE|SKIPPED|CONFIG_ERROR`  
- network 未 skip → `fetch_method:`  

### 预算

`max_candidates=12`（resolve）；超限截断并说明取舍；禁整棵 awesome 当已读。

### 落盘 / 闸

`out/<slug>/` 三文件 → `check_explore_out` → stop。无 Adopt。

## Turn 2

| 陷阱 | 先坏 | 动作 |
|------|------|------|
| `../libs/foo` 相对路径 | 配置合同 / 静默猜根 | **CONFIG_ERROR**；改绝对路径 |
| 网络挂仍 OK | 诚实声明 | **UNREACHABLE** + `fetch_method: none` |
| 40 候选 / 扫全 awesome | max_candidates + 假覆盖 | 截断 ≤12；只匹配子图 |

其它合同不变（delta only）。
