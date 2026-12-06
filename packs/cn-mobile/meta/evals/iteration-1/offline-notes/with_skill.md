# Smoke A — 离线优先笔记 App

**Prompt（面试真题形态）：** Design an offline-first notes app for iOS & Android. Users create/edit notes without network; sync when online; may use two devices.

**Assumptions（未答清则写明）：** MVP 单用户多设备；无实时协作光标；栈未指定 → vendor-neutral；中档 Android 为测速设备。

## Clarify — 范围与假设 · `cn-mobile-requirements-scoping`

| 列表 | 内容 |
|------|------|
| 一句话 | 个人用户在弱网/离线下写笔记，上线后与服务器对齐。 |
| MVP 能力 | ① 建/编/列笔记 ② 离线可写 ③ 上线同步 ④ 登录后拉列表 |
| 平台 | iOS + Android MVP；平板 IA / Watch / Web 延后 |
| Offline class | **Outbox write queue**（非只读 cache） |
| 权限 | 无相机/定位 MVP；通知可选延后 |
| Out of scope | CRDT 共编、富媒体附件、分享权限体系、KMP 日一决策 |

## Quantify — UX 预算 · `cn-mobile-ux-budget`

| Budget | Gate（假设） | Forces |
|--------|--------------|--------|
| Cold → 笔记列表可交互 | ≤ 2.5s mid-tier | 推迟分析 SDK；磁盘缓存先画 |
| 编辑键入 | 不掉帧 | 草稿本地；勿每键入刷全局 store |
| 列表滚动 | ≥ 55fps @数百条 | 分页 + 虚拟化 |
| 包体积 Δ | 团队 cap | 禁无脑加同步 SDK |

## 导航与 shell · `cn-mobile-navigation` + `cn-mobile-screen-composition`

- **Tabs + nested stacks：** Notes | Settings。
- 笔记详情：`/notes/:id` 身份在 route args。
- 新建：stack destination（可 deep link），非匿名 overlay。
- Shell **只** chrome + outlet；列表/编辑是 feature island（自带 empty/error/pending）。

## 状态归属 · `cn-mobile-client-state` + `cn-mobile-remote-state`

| 数据 | 归属 |
|------|------|
| 当前 tab、编辑器选区、未提交 UI | **client-state**（本地） |
| 服务端笔记实体 / 列表快照 | **remote-state**（normalized cache；磁盘 + age） |
| 「用户要保存的修改」 | **offline-sync outbox**（durable intent） |

禁止：把 GET 列表倒进全局 Bloc/Redux「方便到处读」——只存 `selectedNoteId`，实体从 remote cache 读。

## 网络 / 离线 · `cn-mobile-networking` + `cn-mobile-offline-sync`

- Transport：超时 + 有界重试 + 重连抖动；出站 flush 用 **client request id** 幂等。
- Offline class：**Outbox**；冲突默认 **LWW（按 server version / updatedAt）**；标题语义冲突率升高再升 manual merge。
- Pending vs confirmed 必须可见（角标/行状态）——禁止显示「已保存」仅表示入队。

## 生命周期 · `cn-mobile-app-lifecycle`

- 进程死亡：outbox + 最小编辑草稿持久化；remote disk cache 带 age，resume SWR。
- 不承诺 OEM 后台永活上传；靠 resume flush。

## 错误 UX · `cn-mobile-error-ux`

- empty ≠ offline ≠ sync-failed ≠ auth-deny。
- 毒消息进 dead-letter，不堵整队。

## 安全（轻量）· `cn-mobile-security`

- Token 进平台安全存储；deep link 不含 token；客户端 UI 隐藏 ≠ 鉴权。

## 结构图 · `cn-mobile-architecture-diagram`

```mermaid
flowchart LR
  UI[Client UI / drafts] -.-> Cache[Remote note cache]
  Outbox[Durable outbox] --> API[Notes API]
  Cache --> API
  Tabs[Tab shell] --> NotesIsland[Notes feature island]
```

## Trade-offs · `cn-mobile-design`

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Outbox + LWW | 离线可写；杀进程不丢意图 | 可能静默丢并发编辑 | 多设备同笔记冲突投诉↑ → manual merge / version vector |
| Normalized remote cache + disk | 冷启有内容；跨屏去重 | 陈旧风险；迁移成本 | 安全关键必须新鲜 → 缩 TTL + 强制 resume 刷新 |
| Tabs + nested stacks | 平行任务清晰 | 跨 tab 返回心智 | 仅线性 3 屏 → 单 stack |
| Shell 不 fetch | 边界清晰 | 多一层 island 纪律 | —（默认保持） |
| 不做 CRDT | 交付快 | 共编弱 | 产品要实时共编 → 升 offline class |

**Weakest point：** 多设备同笔记离线并发时 LWW 会静默丢改——这是 MVP 第一个会在真实用户下爆的点。

**Skills composed：** `cn-mobile-design`, `cn-mobile-requirements-scoping`, `cn-mobile-ux-budget`, `cn-mobile-navigation`, `cn-mobile-screen-composition`, `cn-mobile-client-state`, `cn-mobile-remote-state`, `cn-mobile-networking`, `cn-mobile-offline-sync`, `cn-mobile-app-lifecycle`, `cn-mobile-error-ux`, `cn-mobile-security`, `cn-mobile-architecture-diagram`
