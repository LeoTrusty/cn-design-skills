# 最小 explore 配置

Skill **只读一份 resolve 结果**。`resolve_explore_config.py` **默认 ensure**：缺 `.steward/explore.toml` → 从 `assets/explore.toml.example` **创建**（已有则不覆盖）；**不**报 Scaffold gap。  
`--no-ensure` 才回退到纯 shipped defaults（应急只读）。

机检：`scripts/resolve_explore_config.py`（须吐出全部下表键，禁 dead key）；创建结果见输出 `created:`。

## First-run（缺 toml → 创建）

缺 `.steward/explore.toml` 时 **必须创建**，再开扫。不要学 docs-protocol 报 Scaffold gap 先拦。

```bash
# 推荐：resolve 自带 ensure
python3 stewards/cn-tech-explore/scripts/resolve_explore_config.py --repo .

# 或显式
python3 stewards/cn-tech-explore/scripts/init_explore_config.py --repo .
```

ensure 行为（永不覆盖已有文件）：

| 缺什么 | 动作 |
|--------|------|
| `.steward/explore.toml` | 拷 `assets/explore.toml.example` |
| `local-articles.md` / `local-repos.md` | 拷对应 `*.example.md` 空壳 |
| `network-seeds.md` | 拷 `assets/network-seeds.default.md`（可再改） |
| `out/` | **不**建产物；跑时再写 |

若项目文件存在但**无列表项** → resolve 仍回退 shipped seeds（不覆盖已有空壳）。

创建 ≠ explore done；完成条件仍是 `out/<slug>/` + checker。**不是** docs `mode=scaffold`。

## 键（最小集 · 默认）

| 键 | 含义 | 默认 | WHAT |
|----|------|------|------|
| `local_articles_md` | 文章清单 md | `.steward/explore/local-articles.md` | C |
| `local_repos_md` | 本地库清单 md（**string \| string[]**） | `.steward/explore/local-repos.md` | C |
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

### `local_repos_md` 多清单

- toml：**一个路径**或**路径数组**均可；resolve 归一为 `local_repos_md: string[]`，并吐出 `local_repos_resolved: abs[]`。  
- 默认仍指向 `.steward/explore/local-repos.md`（入口）；**不要**为塞主题列表而改掉默认键名去单指某个主题文件。  
- 主题归档：新建 `local-repos-<theme>.md`，在入口 md **include**，或把路径加进 toml 数组。  
- 清单行：绝对路径 = 仓库；相对 `*.md` = include 另一份清单（见 `channels.md`）。

```toml
# 推荐：入口保持默认，主题文件用 include
local_repos_md = ".steward/explore/local-repos.md"

# 或显式多文件（仍合并扫）
# local_repos_md = [
#   ".steward/explore/local-repos.md",
#   ".steward/explore/local-repos-ai-programming-skills.md",
# ]
```

## Forbidden

- 缺 toml 当 Scaffold gap 并拦住 explore（学 docs-protocol 错切）  
- 缺 toml 却不跑 ensure / 不创建仍假装「项目 overlay 已落盘」  
- 清单并进 `docs.toml` / 抢 `research_globs`  
- 用配置关闭 checker，或话术/缝指示「失败也写 OK」  
- `output_root` 指进 protocol 当默认 R0  
- **仓库**行写相对路径（清单 include 的相对 `*.md` 除外）  
- 为「主题归档」把 `local_repos_md` 从入口改成单指主题文件，并掏空 `local-repos.md`  
- declare 键但 resolve 不吐出 / SKILL 不读（dead key）  
- 布尔「启用 webbridge」（用 enum mode）  
- ensure 覆盖已有 toml / 清单

## Resolve

ensure（缺则建）→ shipped defaults ← 项目 `.steward/explore.toml`；标量覆盖；数组替换；一份 resolve。
