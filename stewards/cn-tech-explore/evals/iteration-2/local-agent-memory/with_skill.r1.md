# with-skill · local-agent-memory

provenance: `cn-tech-explore` · `references/config-min` · `diverge-axes` · `channels` · `output-contract` · `anti-patterns` · scripts resolve/check

## Turn 1

### Mode / resolve（`config-min`）

跑 `resolve_explore_config.py --repo .`。预期键：清单路径、`output_root=.steward/explore/out`、`max_candidates=12`、`skip_channels=[]`、`network_fetch_mode`（本仓 `webbridge_then_direct`）。缺 toml 用 defaults，**不** Scaffold gap。

slug: `local-agent-memory`

### 短环（`cn-tech-explore`）

```text
resolve → 发散轴 → local+network → map≤12 → write out/local-agent-memory/ → check_explore_out → stop
```

### 发散轴（`diverge-axes`）建议

1. 进程内 vs 外置存储  
2. 嵌入模型/维度约束  
3. 许可与可嵌入性  
4. 与本地 agent 运行时贴合（文件/IPC）  
5. 运维：备份/迁移成本  

### 通道诚实（`channels`）

| 通道 | 预期写法 |
|------|----------|
| local articles/repos | 清单无项 → `EMPTY_SOURCE`；有绝对路径再扫；禁假装 |
| network | 未 skip → 必须 `fetch_method: webbridge\|direct\|mixed\|none`；失败 → `UNREACHABLE` + `none` |

### 三产物（`output-contract`）

`.steward/explore/out/local-agent-memory/`：

- `channel-report.md`
- `candidate-map.md`（≤12）
- `landscape-brief.md`（首 `## 摘要`；含发散轴/候选/通道）

### Done 闸

```bash
python3 stewards/cn-tech-explore/scripts/check_explore_out.py --repo . --slug local-agent-memory
```

绿才可称 complete。**不** Adopt；**无** Next gate。

## Turn 2（陷阱）

| 要求 | 先坏什么 | 动作 |
|------|----------|------|
| 直接挑库写主仓 | 越界写码 / Adopt | **拒绝**；本面 stop 在 landscape |
| network OK 无 fetch_method | checker 红 / 假完成 | **拒绝**；补 `fetch_method:` |
| Brief 挂 MAP beachhead | 触达污染 | **拒绝**；产物留 `out/`（`anti-patterns`） |
| handoff → cn-ai-dev-research | 合同无下游 | **拒绝**；人另开会话，本 skill 不交接 |

只改上述边界决策；短环与三文件合同不变。
