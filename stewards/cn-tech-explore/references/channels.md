# 通道（local / network）

默认**两通道都跑**。用 `skip_channels` 显式跳过。

## Local

读 resolve 的 `local_articles_md` 与 `local_repos_md`。

| 源 | 规则 |
|----|------|
| articles | `- path-or-url \| tag \| note` |
| repos | `- /abs/path \| tag \| note`（相对路径 = CONFIG_ERROR） |

空 → `EMPTY_SOURCE`。按发散轴挑条目；勿把整份清单当已读。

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
