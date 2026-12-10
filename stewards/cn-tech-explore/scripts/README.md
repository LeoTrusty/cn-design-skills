# cn-tech-explore scripts

| Script | Role |
|--------|------|
| `resolve_explore_config.py` | 一份 resolve（含 network_fetch_* / webbridge_*）；缺 toml 用 defaults；非法 mode/skip → exit 1 |
| `check_explore_out.py` | 否决伪 done：三文件 + 状态词 + **fetch_method** + 候选上限 + brief 节形 |

```bash
python3 stewards/cn-tech-explore/scripts/resolve_explore_config.py --repo . --json
python3 stewards/cn-tech-explore/scripts/check_explore_out.py --repo . --slug <slug>
```
