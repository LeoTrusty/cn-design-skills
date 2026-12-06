# Offline-first Notes · iOS & Android 设计定稿

> 编排：`cn-mobile-design` · 交付形状假设：Flutter 单 UI 代码库（iOS + Android）  
> 状态：settled（MVP smoke）  
> 提示词：Design an offline-first notes app for iOS & Android. Users create/edit notes without network; sync when online; may use two devices.

---

## 1. Clarify — 范围与假设 · `cn-mobile-requirements-scoping`

**一句话：** 单用户跨双端笔记 App——无网创建/编辑/删除笔记；联网后推送 outbox 并拉取对端变更；两台设备可交错离线写同一笔记。

| 项 | 假设（写明后继续） |
|----|-------------------|
| 客户端 | iOS + Android 手机优先；平板仅拉伸，不单独 IA |
| 交付形状 | **Flutter** 主 UI；**无** Hybrid WebView / 无 CMP 全 UI / 无 KMP（MVP） |
| 账号 | 同步需登录；登录前可在本机写「未绑定」草稿，绑定后一次性迁入账号 vault |
| 内容 | 纯文本 / Markdown 正文；附件、协作、分享、文件夹树 **MVP 不做** |
| 离线等级 | **Write-queue + multi-writer reconcile**（非「只读缓存冒充 offline-first」） |
| 权限 | 无相机/定位；可选通知仅作「冲突待处理」软提醒（不挡 MVP） |
| 商店 | 常规消费类；笔记正文属用户数据 → 需声明数据用途；后台 sync 不承诺常驻 |

### MVP 能力（2–4）

1. **本机读写：** 创建 / 编辑 / 删除笔记；进程被杀不丢未同步意图  
2. **列表与打开：** 按更新时间列笔记；打开即编辑  
3. **联网同步：** 连通后 flush outbox + pull delta；可见 pending ≠ confirmed  
4. **双端冲突：** 同笔记双设备离线改 → 可检测冲突并让用户选（保留本地 / 保留远端 / 另存副本）

### MVP 屏幕

| 目的地 | 用途 | 形态 |
|--------|------|------|
| NotesList | 笔记列表 + 新建入口 + 同步徽标 | 原生（Flutter） |
| NoteEditor | 标题 + 正文；自动落盘 | 原生 |
| ConflictReview | 冲突三选一 | 原生（栈内目的地） |
| Account / Sync | 登录、上次同步、失败项、登出 | 原生 |
| Login | 鉴权 | 原生 |

**关键 empty / error / deny / offline：** 空列表、离线横幅、outbox 失败项、401/会话过期、冲突待处理、磁盘满/库损坏软失败。

### Out of scope

协作编辑 / CRDT、附件与图床、文件夹/标签体系、Web/桌面端、Watch、推送驱动实时合并、端到端加密（可后续加）、KMP 共享域、Hybrid H5 笔记页。

---

## 2. Quantify — UX 预算 · `cn-mobile-ux-budget`

假设设备 / 网络：中档 Android（≥4GB）+ 老款 iPhone；无线电 4G 抖动。门控用 lab + 后续字段 p75。

| 预算 | 目标 | 强迫动作 |
|------|------|----------|
| Cold → 列表可交互 | ≤ **2.0s** mid-tier | 首屏只开本地库；分析 / 推送 SDK 延后；禁止主线程同步大迁移 |
| 打开笔记 → 可键入 | ≤ **150ms**（本机已有行） | Editor 读本地行；不同步阻塞 IME |
| 列表滚动 | ≥ **55fps** @ 代表性 500 条 | 虚拟列表；行只渲染 title + 摘要 + sync chip |
| 同步不挡编辑 | flush / pull 在 isolate / 后台队列 | UI 只订 outbox 深度与状态枚举 |
| 包体 Δ | 团队硬顶（建议首发 IPA/APK 关注 SQLite/加密插件） | 禁无关 SDK 上关键路径 |
| 最长离线可写 | **≥ 7 天**（产品承诺） | 本地为工作副本；outbox 持久 + 迁移测试 |

---

## 3. Compose — 导航与屏幕 · `cn-mobile-navigation` + `cn-mobile-screen-composition`

### 3.1 Shell / 目的地

**单栈 + 顶层可选 Settings 入口**（并行任务少，不上 Tab 也可）：

- Root stack：`NotesList` → `NoteEditor(noteId)` →（可选）`ConflictReview(noteId)`
- 平行：`AccountSync`、`Login`（auth gate：同步与冲突拉取需会话；本机列表/编辑在已有本地 vault 时可无会话）

路由身份：`noteId`（客户端生成的 UUID，创建即稳定）进 args；草稿键入不进路由。

Deep link（MVP 弱）：`app://notes/{noteId}` allowlist；冷启 → 若需登录则 **deferred intent** 持久到路由完成。无 token 进 query。

### 3.2 Feature islands

| Island | 拥有 | 不拥有 |
|--------|------|--------|
| NotesListIsland | 列表查询（本地库）、空态、同步 chip | HTTP |
| NoteEditorIsland | 标题/正文草稿缓冲 → 落盘 + enqueue | 冲突策略 UI 细节可下沉 Conflict island |
| SyncAccountIsland | 会话 UI、失败项列表、手动「立即同步」 | 业务鉴权结论（服务器说了算） |
| ConflictIsland | 三方文案对比与选择结果 → enqueue 决议 | 传输重试细节 |

Shell 只做 chrome + outlet；不拉笔记域 API。

```mermaid
flowchart TB
  Root[Root Stack]
  Root --> List[NotesList]
  Root --> Editor[NoteEditor noteId]
  Root --> Conflict[ConflictReview noteId]
  Root --> Account[AccountSync]
  Root --> Login[Login]
  List -->|push| Editor
  List -->|badge| Conflict
  Account -->|auth gate| Login
```

---

## 4. Compose — 状态归属 · `cn-mobile-client-state` + `cn-mobile-remote-state` + `cn-mobile-offline-sync`

### 4.1 所有权切分（offline-first 关键）

| 数据 | 归属 | 寿命 |
|------|------|------|
| IME 未落盘的瞬时缓冲 | **Client**（Editor local） | remount 前；定时/失焦 flush 到本地库 |
| 笔记实体工作副本（title/body/updatedAt/baseRev） | **本地持久仓库**（offline 工作副本，非「远程 cache 冒充」） | 进程死亡仍在 |
| Outbox 意图（create/update/delete + clientRequestId） | **`cn-mobile-offline-sync` 耐久队列** | 直至 confirmed 或 dead-letter |
| 同步游标 / 账号 profile / 会话元数据 | **Remote-state**（可 disk-backed + age） | SWR：前台/重连刷新 |
| 选中 noteId、列表滚动、sheet 开闭 | **Client**（local / route args） | 路由保留 noteId |

**禁令：** 不要把 GET 笔记列表再抄进全局 Bloc/Riverpod「方便读」——UI 订本地仓库 + outbox 投影；远程拉取的结果 **merge 进本地仓库**，而不是第二份 API cache 给屏幕当 SoT。

### 4.2 离线等级与冲突策略 · `cn-mobile-offline-sync`

| 实体族 | Offline class | 冲突策略 | 说明 |
|--------|---------------|----------|------|
| Note | Outbox + local working copy | **baseRev 乐观并发**；冲突 → **Manual merge UX**（保留本地 / 远端 / 另存副本） | 双设备是一等压力；禁止纯设备墙钟 LWW 静默丢稿 |
| Note soft-delete | Outbox | 删除 vs 编辑冲突 → MVP：**编辑胜出并取消删除意图**，并说明 | 写进假设，避免隐式 |
| Account/session | Online + secure storage | Server-wins | 无离线改密 |

Flush 语义：

1. 本地写立刻可见（乐观 UI = 本地已提交，**不等于**服务器 ACK）。  
2. Outbox 项状态：`queued → in_flight → confirmed | failed | dead_letter`。  
3. 每条 mutation 带 **clientRequestId**（幂等）；服务器按 id 去重。  
4. Pull：按 sync cursor 拉 delta；应用到本地时若 `serverRev != local.baseRev` 且本地有未确认编辑 → 标记 `conflict`，不覆盖。  
5. Poison：单条 dead-letter，**不阻塞**整队；Account 页可见失败项 + 重试/丢弃。

### 4.3 接口交互层 / 网络 / BFF · `cn-mobile-networking`

| 决策 | 选择 |
|------|------|
| Facade | `NotesSyncApi` — **唯一** 可拼 URL / 头 / 解 wire JSON；island **禁止** HTTP |
| Wire → domain | 仅 facade 映射；NotesDB / outbox 只存 domain |
| Edge | **Direct domain APIs** → **BFF = skip**（单资源、形状稳定；列表不靠远端聚合） |
| 何时改 BFF | 首页要拼 account+tags+附件元数据且 RTT/字节超预算 → 开 `GET /mobile/bff/notes-home`（只塑形） |
| 运输 | 超时 + 有界重试 + jitter；offline 暂停 in_flight；`Retry-After` |
| 错误信封 | `unauthenticated \| conflict \| validation \| unavailable \| rate_limited` |

#### A. Edge API catalog（BFF=skip ⇒ 下列即客户端会打的全部边）

| op id | Method + path | kind | request (wire) | response (wire) | auth | notes |
|-------|---------------|------|----------------|-----------------|------|-------|
| `notes.sync` | `POST /v1/notes/sync` | sync-batch | `{ cursor, pushes:[{ clientRequestId, noteId?, baseRev?, op, title?, body? }] }` | `{ cursor, acks:[{clientRequestId, serverRev}], pulls:[{noteId, rev, title, body, deleted}], conflicts:[{noteId, server, clientHint}] }` | bearer | **1 RTT** push+pull；MVP 主边 |
| `session.me` | `GET /v1/me` | query | — | `{ userId, displayName }` | bearer | remote-state；非笔记 SoT |
| `auth.refresh` | `POST /v1/auth/refresh` | mutation | `{ refreshToken }` | `{ accessToken, refreshToken? }` | refresh | 401 恢复；不经 UI |

**不做（刻意不进 catalog）：** `GET /v1/notes`、`GET /v1/notes/{id}` 作为列表/编辑器读路径——首屏 SoT 是 **本地 NotesDB**，避免第二份远程 list cache。

#### B. Interaction map（TanStack Query 概念；不绑具体库）

| UI / 系统意图 | key（类 queryKey） | kind | fn → op | enabled | staleTime / refetch | onSuccess（类 invalidate / setQueryData） | UI 实际观察的 SoT |
|---------------|-------------------|------|---------|---------|---------------------|------------------------------------------|-------------------|
| 打开列表 / 搜索 | — | **local-read** | — | always | — | — | **NotesDB** + outbox 投影（pending chip） |
| 打开编辑器 | — | **local-read** | — | noteId 在库 | — | — | **NotesDB** 行；草稿 = client buffer |
| 键入保存 | — | **local-write** | enqueue outbox（**无 HTTP**） | always | — | 行立即可见；chip=`未同步` | NotesDB + outbox |
| 前台 / 重连 /「立即同步」 | `["notes","sync"]` | **mutation** | `NotesSyncApi.sync` → `notes.sync` | `online && authed && (outbox>0 \|\| cursor stale)` | n/a；触发 = resume / reconnect / CTA | `acks`→confirmed；`pulls` **merge** NotesDB；`conflicts`→标记；`set cursor` | Sync chip + 列表徽章 |
| 账号头 / 登录态 | `["session","me"]` | **query** | → `session.me` | authed | staleTime **5m**；`refetchOnResume` / reconnect | `setQuery` remote-state | Account / Sync 岛 |
| Token 将过期 / 401 | `["auth","refresh"]` | **mutation** | → `auth.refresh` | refresh 存在 | n/a | 换 access；**再**跑 `["notes","sync"]`；失败 → 登录门 | 安全存储；同步门闩 |

**对照 TanStack：**

| 概念 | 本设计落点 |
|------|------------|
| `queryKey` / `mutationKey` | `["session","me"]`、`["notes","sync"]`、`["auth","refresh"]` |
| `queryFn` / `mutationFn` | 只进 `NotesSyncApi`；指向上表 op |
| `enabled` | 未登录 / 离线 / 空 outbox 不打 sync |
| `staleTime` + refetchOnFocus/Reconnect | session 5m + resume；sync 用事件触发而非轮询 |
| `invalidateQueries` / `setQueryData` | sync 成功 = merge 本地库 + 更新 cursor（不是 refetch 虚构的 `notes.list`） |
| `retry` / cancel | 幂等 sync 有界重试；新 sync generation 取消旧 in_flight |
| `isPending` | outbox `in_flight` → UX pending≠confirmed |

#### C. 时序（主路径）

```text
冷启 → local-read NotesDB（0 网）→ 渲染列表
编辑 → local-write + outbox enqueue（仍 0 网）
online + resume → mutation ["notes","sync"] → POST /v1/notes/sync
                 → merge pulls / acks → chips 变已同步或进 Conflict
```

---

## 5. Compose — 生命周期 · `cn-mobile-app-lifecycle`

| 类 | 策略 |
|----|------|
| 编辑缓冲 | 短防抖写入本地库（失焦/后台必落盘） |
| Outbox | 耐久；**不承诺** OEM 后台常驻上传 |
| 触发 flush | App **foreground / resume**、连通性恢复、用户点「立即同步」 |
| 远程元数据 | Disk-backed cursor + age；resume 时 SWR |
| 杀进程中途 | in_flight 回 queued（靠 clientRequestId 防双写） |
| Deep link | Deferred intent 持久到登录完成 |

**禁止：** 把「后台一定会传完」写成产品文案。

---

## 6. Compose — 错误 / 降级 UX · `cn-mobile-error-ux`

| 场景 | 呈现 | 恢复 |
|------|------|------|
| 无网 | 全局非阻塞横幅「离线 · 仅本机」 | 自动；可点开 Sync 页 |
| Outbox pending | 列表行 / 编辑器 chip：`未同步` | 等连通；不宣称「已保存到云端」 |
| Flush failed | Sync 页失败项 + 行内感叹号 | 重试 / 编辑后重入队 / 丢弃（需确认） |
| Conflict | 列表徽章 + 进 ConflictReview | 三选一后变 confirmed 路径 |
| 401 | 阻塞同步；本地仍可读可写 | 重新登录；deferred 同步 |
| 空库 | 列表 empty +「写第一条」 | CTA → Editor |
| 库损坏 / 磁盘满 | 启动软错误 + 导出/清空指引 | 不崩成白屏循环 |

**pending ≠ confirmed** 为硬规则：文案与图标必须可区分。

---

## 7. Compose — 性能要点 · `cn-mobile-runtime-perf`

- 冷启：只打开本地 DB + 首屏列表 query；同步引擎懒启动。  
- 列表虚拟化；摘要预计算列，避免行内 Markdown 全量 parse。  
- 大正文：Editor 避免无界全树 rebuild；持久化走后台 isolate。  
- 同步 JSON 编解码离开 UI isolate。

---

## 8. Compose — 安全 · `cn-mobile-security`

| 面 | MVP 做法 |
|----|----------|
| Authz | 服务器强制按 `userId` 隔离笔记；客户端隐藏不是授权 |
| Token | Access 短命 + Refresh 存 **Keychain / Keystore**；禁明文 prefs / 日志 |
| 静止数据 | 本地库 **SQLCipher 或等价 at-rest**（笔记正文敏感）；密钥绑设备安全硬件 |
| Deep link | Host/path allowlist；无秘密进 URL |
| Binary | 无第三方私密 API key；仅 public origin |
| Pinning | MVP **不做**（消费笔记）；若企业版再评估 + 双 pin 轮换 |

---

## 9. Compose — 无障碍 · `cn-mobile-a11y`

关键旅程 VoiceOver / TalkBack 可独立完成：

1. 新建笔记并输入标题/正文  
2. 返回列表并确认「未同步」状态可读  
3. 冲突页三个选项有明确 accessibilityLabel  

要求：平台控件优先；icon-only 同步按钮必有标签；冲突/错误 **礼貌通告**；Dynamic Type 下 Editor/列表不裁切；禁「仅滑动才能删除」——提供按钮路径。

---

## 10. Stress / Pivot · `cn-mobile-design`

**压力推演**

| 故障 | 表现 | 缓解 |
|------|------|------|
| 双端同笔记离线长文 | 冲突率升 | Manual UX；可选「另存副本」保稿 |
| 重连风暴 | 双设备同时 flush | jitter + batch sync；服务器限流 → 429 有界退 |
| Poison mutation | 一坏单卡死 | dead-letter 隔离 |
| 乐观「已保存」误解 | 用户换机以为云端有 | pending chip + 文案审计 |
| 长离线 outbox 爆 | 同步久、耗电 | 深度/最老年龄可观测；大包分批 |
| 杀进程 + 非幂等 | 双写 | clientRequestId 硬依赖 |

**Pivot 触发**

- 需要实时协作多人光标 → 引入 CRDT / 运维级 merge（推翻「按笔记 manual」假设）  
- 附件/大二进制 → 对象存储 + 分片 outbox；现同步 RTT 假设失效  
- 多团队 / 多端（含 Web）要共享域逻辑 → 再评估 **KMP domain**（非 CMP 必上）  
- 合规要求 E2E → 加密模型与同步冲突检测重画

---

## 11. Architecture diagram · `cn-mobile-architecture-diagram`

主视图：**状态 / 同步所有权**（非 logo 墙）。

```mermaid
flowchart LR
  subgraph UI["Flutter UI"]
    ListUI[NotesListIsland]
    EdUI[NoteEditorIsland]
    SyncUI[SyncAccountIsland]
    ConfUI[ConflictIsland]
  end

  subgraph Client["Client state"]
    Draft[Editor buffer / chrome]
    Sel[selectedNoteId]
  end

  subgraph Local["Durable on device"]
    NotesDB[(Notes working copy)]
    Outbox[(Outbox intents)]
  end

  subgraph Remote["Remote / edge · BFF=skip"]
    Facade[NotesSyncApi facade]
    SyncOp["mutation notes.sync\nPOST /v1/notes/sync"]
    MeOp["query session.me\nGET /v1/me"]
  end

  ListUI --> NotesDB
  EdUI --> Draft
  Draft -->|debounce persist| NotesDB
  EdUI -->|enqueue · no HTTP| Outbox
  SyncUI --> Outbox
  ConfUI -->|resolution intent| Outbox

  Outbox -->|"key [notes,sync]"| Facade
  Facade --> SyncOp
  SyncOp -->|acks + pulls merge| NotesDB
  Facade -->|"key [session,me]"| MeOp
  MeOp -.->|staleTime 5m SWR| SyncUI
```

失败边界：可选 Sync/Conflict island 错误不炸列表；全局仅 offline / session banner。

---

## 12. Trade-offs · `cn-mobile-design`

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Flutter 单代码库 | 双端一套 UI；交付便宜 | 极端平台 UI / 插件缺口 | 核心旅程被平台能力卡住或包体/桥接预算连续不达标 |
| 本地工作副本 + Outbox（真·可写离线） | 无网可写；杀进程不丢意图 | 队列/迁移/冲突复杂度 | 产品改成「仅在线编辑」→ 降为 read-cache |
| Direct sync API（BFF skip） | 少一跳；契约简单 | 客户端承担 batch/游标细节 | 出现多资源瀑布或要给 Web 不同形状 → per-family BFF |
| baseRev + Manual conflict UX | 双设备不静默丢稿 | 冲突 UI/文案成本；偶发打断 | 冲突率极低且用户接受 LWW → 可自动；协作多人 → CRDT |
| 删除 vs 编辑：编辑胜 | 少丢正文 | 删除意图可能被「复活」 | 删除投诉上升 → 冲突屏显式选 |
| Foreground/resume flush（不承诺 BG） | 符合 OEM 现实；审核简单 | 切后台后延迟上传 | 字段显示 pending 过老且业务强依赖 → 有限 BGTask + 仍保留 resume |
| SQLCipher at-rest | 降低失窃设备读库风险 | 密钥/迁移/性能税 | 威胁模型降为纯本地玩具笔记可关；升 E2E 则重画 |
| 单栈导航 | IA 简单 | 设置/同步入口弱并行 | 设置与列表同等高频 → Tabs |

---

## 13. Weakest point · `cn-mobile-design`

**双设备长时间离线后同笔记冲突：** Manual merge 依赖用户理解与操作；若用户忽视徽章或在冲突未决时继续键入，最易先出现「以为同步了 / 选错副本」的信任事故——不是冷启或列表帧率先崩。

---

## 14. Skills composed · `cn-mobile-design`

`cn-mobile-requirements-scoping` · `cn-mobile-ux-budget` · `cn-mobile-navigation` · `cn-mobile-screen-composition` · `cn-mobile-client-state` · `cn-mobile-remote-state` · `cn-mobile-networking` · `cn-mobile-offline-sync` · `cn-mobile-app-lifecycle` · `cn-mobile-error-ux` · `cn-mobile-runtime-perf` · `cn-mobile-security` · `cn-mobile-a11y` · `cn-mobile-architecture-diagram`

未编入（MVP 明确不需要）：`cn-mobile-hybrid-webview` · `cn-mobile-feature-flags` · `cn-mobile-observability`（上线前应补 outbox 深度/冲突率/冷启 RUM）· `cn-mobile-scaling-evolution`
