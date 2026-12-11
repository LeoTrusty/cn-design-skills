# cn-tech-explore scripts

| Script | Role |
|--------|------|
| `resolve_explore_config.py` | 一份 resolve；**默认 ensure** 缺 toml/清单/seeds → 创建；`--no-ensure` 只读；非法 mode/skip → exit 1 |
| `init_explore_config.py` | 仅 ensure（toml + local 壳 + network-seeds）；不覆盖已有 |
| `check_explore_out.py` | 否决伪 done：三文件 + 状态词 + **fetch_method** + 候选上限 + brief 节形 |

```bash
python3 stewards/cn-tech-explore/scripts/resolve_explore_config.py --repo . --json
python3 stewards/cn-tech-explore/scripts/init_explore_config.py --repo .
python3 stewards/cn-tech-explore/scripts/check_explore_out.py --repo . --slug <slug>
```

ensure 细节：`references/config-min.md` · First-run。
