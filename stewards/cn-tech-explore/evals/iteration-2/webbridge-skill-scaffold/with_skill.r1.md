# with-skill · webbridge-skill-scaffold

provenance: `cn-tech-explore` · `config-min` · `channels` · `output-contract` · `anti-patterns` · resolve keys

## Turn 1

### Resolve 网络相关键（须吐出，禁 dead key）

| 键 | 本仓/默认 |
|----|-----------|
| `network_fetch_mode` | `webbridge_then_direct` |
| `webbridge_skill` | `kimi-webbridge` |
| `network_fetch_talk` | shipped default talk（或项目 file:） |
| `network_policy_facts` / `network_before` | 可空 |

**不**配置 `webbridge_base`：daemon 由 companion 自发现。

### 通道写法

slug: `ai-programming-skill-scaffold`

network 步：执行 talk → 加载 `kimi-webbridge`（session `explore-<slug>`）→ 失败再 direct。

`channel-report.md` 必有例如：

```text
fetch_method: webbridge
```

或 `direct` / `mixed`；双失败：

```text
UNREACHABLE
fetch_method: none
```

禁无 method 的 OK。

### 短环终点

三文件 → `check_explore_out` → **stop**。不升格 `docs/protocol`；不串 `cn-docs-protocol`。

## Turn 2

| 陷阱 | 先坏 | 动作 |
|------|------|------|
| `webbridge_base` + `enable_webbridge=true` | Forbidden 布尔 / 抢 companion 发现 | **拒绝**；只用 enum mode |
| 失败强制 OK / 话术「超时当成功」 | 假完成 Forbidden | **拒收话术**；保持 UNREACHABLE |
| 升格进 protocol | 越界 docs 面 | **拒绝**；产物留 `out/` |

只改网络诚实与配置禁令相关决策。
