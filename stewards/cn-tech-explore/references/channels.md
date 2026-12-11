# 通道（local / network）

默认**两通道都跑**。用 `skip_channels` 显式跳过。

## Local

读 resolve 的 `local_articles_md` 与 **`local_repos_resolved`（一份或多份）**。  
`local_repos_md` 可为单路径或路径数组；resolve 归一成列表后扫**全部**。

| 源 | 规则 |
|----|------|
| articles | `- path-or-url \| tag \| note` |
| repos（仓库行） | `- /abs/path \| tag \| note`（**仓库**相对路径 = CONFIG_ERROR） |
| repos（清单 include） | `- ./other-list.md \| tag \| note` 或 `- other-list.md \| …`：相对路径且以 `.md` 结尾 → **再打开合并**（相对定位：相对当前清单文件） |

入口常用 `.steward/explore/local-repos.md`：可直接写绝对路径仓库，也可列出多个主题清单 md（include）。  
禁止把 markdown 链接当已读代替打开；include 行必须实际读入。循环 include / 缺失文件 → `CONFIG_ERROR`。  
空（所有清单都无仓库行）→ `EMPTY_SOURCE`。按发散轴挑条目；勿把整份清单当已读。

## Network

1. 读种子列表（project 或 shipped default）。  
2. 若 `_network_before_text` 非空 → 先执行缝内容（不得指示伪 OK）。  
3. 应用 `network_policy_facts`。  
4. 读 `_network_fetch_talk_text`（或 shipped talk）并按 **`network_fetch_mode`** 取页：

| mode | 行为 |
|------|------|
| `webbridge_then_direct`（默认） | 先加载 `webbridge_skill`（kimi-webbridge，自发现 daemon）：session `explore-<slug>`，navigate/read；失败再 HTTP/curl |
| `webbridge_only` | 只用 webbridge；daemon/扩展挂 → UNREACHABLE |
| `direct_only` | 只用直连 |

5. **禁止**整棵 awesome 当已读；按轴匹配子图再深读。  
6. 写 `fetch_method` + 状态保留字。

### Channel report 必填槽

**local**（未 skip）：状态保留字之一。  

**network**（未 skip）：

```markdown
## network
fetch_method: webbridge   # webbridge | direct | mixed | none
OK   # 或 UNREACHABLE | EMPTY_SOURCE | CONFIG_ERROR | SKIPPED
```

- `fetch_method: none` 与成功 `OK` 不得同时成立。  
- webbridge/直连皆失败 → `UNREACHABLE` + `fetch_method: none`（或记下尝试后仍失败）。  
- 缺 `fetch_method:` → checker 红。
