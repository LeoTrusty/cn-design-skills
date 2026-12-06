# Smoke B — 消费级 Feed App（冷启动 / 导航 / 状态）

**Prompt：** Design a consumer social/feed mobile app. Focus on cold start, home feed, post detail, profile. Online-first; cache OK. Push deep links to a post.

**Assumptions：** iOS+Android；中档机；MVP 无直播/商城；栈中立。

## Clarify — 范围与假设 · `cn-mobile-requirements-scoping`

| 列表 | 内容 |
|------|------|
| 一句话 | 用户快速进入信息流，点开帖子，经推送/链接直达详情。 |
| MVP | ① 冷启进 Feed ② 无限列表 ③ 帖子详情 ④ 个人页 ⑤ 深链打开帖子 |
| Offline class | **Read-through cache only**（可刷缓存；发帖需网——发帖可二期） |
| Out of scope | 离线发帖 outbox、直播、消息盒子完整 IM、多账号切换 |

## Quantify — UX 预算 · `cn-mobile-ux-budget`

| Budget | Gate | Forces |
|--------|------|--------|
| Cold → Feed 首屏可交互 | ≤ 2–3s mid-tier | 推迟非关键 SDK；磁盘 feed 快照 |
| Feed 滚动 | ≥ 55fps | 分页 + 虚拟化 + 图片解码预算 |
| 详情打开 | 感知 < 300ms 有骨架/缓存 | prefetch on intent |
| 包体积 | 团队 cap | 审计图片/播放器 SDK |

## 导航与 shell · `cn-mobile-navigation` + `cn-mobile-screen-composition`

- **Tabs + nested stacks：** Home | Search | Profile（MVP 可先 Home+Profile）。
- 帖子详情：`/posts/:id`；推送 → **deferred deep link**（冷启→登录门→目标）。
- Feed / Detail / Profile = feature islands；Tab shell 不拉帖子 API。

## 状态归属 · `cn-mobile-client-state` + `cn-mobile-remote-state`

| 数据 | 归属 |
|------|------|
| Tab 选择、临时 filter sheet | client-state |
| Feed 页/帖子实体/作者卡片 | remote-state（normalized；list 与 detail 共享 id） |
| 发帖草稿（若二期） | client 至提交；成功后 invalidate feed |

新鲜度：Feed 短 stale（前台/下拉刷新）；Profile 分钟级。

## 网络 / 性能 · `cn-mobile-networking` + `cn-mobile-runtime-perf`

- 分页 cursor；key 变取消 in-flight；弱网超时可见重试。
- 列表虚拟化；缩略图解码尺寸；冷启 defer analytics。
- Prefetch：列表将可见行 / 点击意图时拉详情（命中率低则停）。

## 生命周期 · `cn-mobile-app-lifecycle`

- Disk-backed remote cache + age；resume 合并刷新（防 thundering herd）。
- Deferred link 持久到路由完成。

## 错误 / a11y（底线）· `cn-mobile-error-ux` + `cn-mobile-a11y`

- Feed 失败：保留陈旧列表 +「无法刷新」；空≠错。
- 详情 missing：screen-level not-found。
- 关键按钮 label；大字号抽检 Feed+详情。

## 可观测 / 灰度 · `cn-mobile-observability` + `cn-mobile-feature-flags`

- 冷启/滚动掉帧/崩溃带 release 身份。
- 新 Feed 算法：release flag + store staged；kill ≠ 鉴权。

## 结构图 · `cn-mobile-architecture-diagram`

```mermaid
flowchart TB
  Tabs[Tab shell] --> Home[Home stack]
  Home --> Feed[Feed island]
  Home --> Detail[Post detail island]
  Feed -.-> Cache[Remote cache]
  Detail -.-> Cache
  Link[Deferred deep link] --> Detail
```

## Trade-offs · `cn-mobile-design`

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Read-cache only（非 outbox） | 简单；够「能刷」 | 不能离线发帖 | 产品要离线发 → 升 offline class |
| Normalized remote cache | 列表/详情去重 | key 纪律 | 团队无法约定 key → 收紧文档/工具 |
| Tabs + deferred deep link | IA 清晰；推送可达 | 实现复杂度 | 无推送/无登录 → 简化门 |
| Prefetch on intent | 详情体感快 | 费流量 | 命中率低 → 停 |
| Defer SDK on cold start | 过 2–3s 门 | 早期无分析 | 启动门已满足且要早期漏斗 → 再搬回 |

**Weakest point：** 图片/视频解码与第三方播放器最容易先打穿帧预算与包体积——列表单元格复杂度会先于「状态库选型」爆。

**Skills composed：** `cn-mobile-design`, `cn-mobile-requirements-scoping`, `cn-mobile-ux-budget`, `cn-mobile-navigation`, `cn-mobile-screen-composition`, `cn-mobile-client-state`, `cn-mobile-remote-state`, `cn-mobile-networking`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-error-ux`, `cn-mobile-a11y`, `cn-mobile-observability`, `cn-mobile-feature-flags`, `cn-mobile-architecture-diagram`
