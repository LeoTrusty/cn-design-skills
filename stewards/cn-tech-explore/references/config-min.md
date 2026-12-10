# 最小 explore 配置

Skill **只读一份 resolve 结果**。缺 `.steward/explore.toml` → shipped defaults，**不**报 Scaffold gap。

机检：`scripts/resolve_explore_config.py`（须吐出全部下表键，禁 dead key）。

## 键（最小集 · 默认）

| 键 | 含义 | 默认 | WHAT |
|----|------|------|------|
| `local_articles_md` | 文章清单 md | `.steward/explore/local-articles.md` | C |
| `local_repos_md` | 本地开源库绝对路径清单 | `.steward/explore/local-repos.md` | C |
| `network_seeds_md` | 网络种子清单 | `.steward/explore/network-seeds.md` | C |
| `output_root` | Landscape 落盘根 | `.steward/explore/out` | C |
| `skip_channels` | 显式跳过 `local`/`network`；空=双开 | `[]` | C |
| `max_candidates` | 候选图行数上限 | `12` | C |
| `config_path` | 本配置位置 | `.steward/explore.toml` | C |
| `network_fetch_mode` | 取数阶梯 | `webbridge_then_direct` | C |
| `webbridge_skill` | companion skill 名（极少改） | `kimi-webbridge` | C |
| `network_fetch_talk` | 取数话术（双模） | 空 → shipped default | B |
| `network_policy_facts` | 网络政策事实（双模列表） | `[]` | A |
| `network_before` | 网络步前缝（空=no-op） | `""` | B 缝 |

`network_fetch_mode`：`webbridge_then_direct` \| `webbridge_only` \| `direct_only`。  
**不暴露** `webbridge_base`：daemon 地址由 companion（`kimi-webbridge` status/start）自发现，不是 explore 配置面。  
项目 toml **通常只改** `network_fetch_mode`（或全用 shipped 默认、toml 不写网络键）。

`network_seeds_md` 无列表项 → 回退 shipped network seeds default。  
`local_*` 缺失 → 空清单 + `EMPTY_SOURCE`。

## Forbidden

- 清单并进 `docs.toml` / 抢 `research_globs`  
- 用配置关闭 checker，或话术/缝指示「失败也写 OK」  
- `output_root` 指进 protocol 当默认 R0  
- repos 相对路径  
- declare 键但 resolve 不吐出 / SKILL 不读（dead key）  
- 布尔「启用 webbridge」（用 enum mode）

## Resolve

shipped defaults ← 项目 `.steward/explore.toml`；标量覆盖；数组替换；一份 resolve。
