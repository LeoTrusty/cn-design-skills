# cn-tech-explore 场景开口

输入够用即可。产物落 `.steward/explore/out/<slug>/`；跑完 checker 再称 done。

## 0 新仓缺 toml（创建，勿 scaffold）

```text
用 cn-tech-explore：新仓还没有 .steward/explore.toml。
跑 resolve（默认 ensure）创建 toml + 空 local 清单壳，再摸「X」landscape。
缺 toml 不是 Scaffold gap；不要学 docs-protocol 先拦。
slug: greenfield-ensure-toml
```

## 1 广域摸技术栈

```text
用 cn-tech-explore：
想摸清「本地优先的 agent 记忆 / 向量存储」有哪些常见选项。
本地 articles/repos 按现有 .steward/explore 清单扫；网络用默认 awesome 种子。
slug: local-agent-memory
不要写码，不要做 Adopt 终裁。
```

## 2 只有本地库清单

```text
cn-tech-explore：对照我们盘上的几个 OSS 绝对路径，按「可嵌入 CLI + 许可宽松」发散扫一圈。
network 照常；本地 articles 可能为空就标 EMPTY_SOURCE。
```

## 3 网络走 webbridge（raw 易超时）

```text
cn-tech-explore：继续摸 AI skill 项目搭法。
network_fetch_mode 已是 webbridge_then_direct；请按 resolve 话术用 kimi-webbridge 读 network seeds。
slug: ai-programming-skill-scaffold
channel-report 必须写 fetch_method；失败不要标 OK。
```

## 4 负例（不该用本 skill）

| 开口 | 去哪 |
|------|------|
| 「这篇博客方案能不能进主仓」 | `cn-ai-dev-research` |
| 「把笔记升格成 protocol」 | `cn-docs-protocol` |
| 「直接实现这个库的封装」 | `cn-ai-dev-*` iterate |
