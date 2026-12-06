# Consumer Social / Feed · iOS & Android 设计定稿

> 编排：`cn-mobile-design` · 交付形状假设：React Native 单 UI 代码库（iOS + Android）  
> 状态：settled（MVP smoke）  
> 提示词：Design a consumer social/feed mobile app. Focus on cold start, home feed, post detail, profile. Online-first; cache OK. Push deep links to a post.

---

## 1. Clarify — 范围与假设 · `cn-mobile-requirements-scoping`

**一句话：** 消费级社交信息流 App——用户冷启尽快看到首页流；点开帖子看详情；进个人页；推送 / 外链可落到指定帖；**在线优先**，允许磁盘读缓存加速冷启与弱网，**不**做离线发帖队列。

| 项 | 假设（写明后继续） |
|----|-------------------|
| 客户端 | iOS + Android 手机优先；平板仅拉伸，不单独 IA |
| 交付形状 | **React Native** 主 UI；**无** Hybrid WebView 核心旅程 / 无 CMP 全 UI / 无 KMP（MVP） |
| 账号 | 浏览公开流可游客；点赞/关注/发帖需登录；推送深链若需登录则 **deferred intent** |
| 内容 | 图文帖（文案 + 1–N 图）；视频、直播、Stories、私信、评论楼中楼 **MVP 不做** |
| 离线等级 | **Online-first + read-through disk cache**（SWR）；写操作需在线；**非** outbox / multi-writer |
| 权限 | 推送通知（深链入口）；相册/相机仅发帖时再要（发帖 UI 可后置）；无定位 |
| 商店 | 常规消费类；推送 / 追踪声明按地区；不承诺后台常驻拉流 |

### MVP 能力（2–4）

1. **冷启 → 首页可交互：** 有磁盘缓存则先画流，再后台 SWR；无缓存则 skeleton → 首屏 feed  
2. **首页信息流：** 游标分页；下拉刷新；行内作者头像/昵称/摘要/封面  
3. **帖子详情：** 由 feed / profile / **推送·Universal Link** 进入；按 `postId` 拉取或命中归一化缓存  
4. **个人页：** 本人 Tab + 他人从帖作者进入；头像/简介/其帖子列表（可简化）

### MVP 屏幕

| 目的地 | 用途 | 形态 |
|--------|------|------|
| HomeFeed | 首页信息流 | 原生（RN） |
| PostDetail | 帖正文 + 图 + 作者入口 | 原生 |
| Profile（me / other） | 资料 + 其帖列表 | 原生 |
| Login | 鉴权门（点赞/发帖/部分推送后续动作） | 原生 |
| （可选后置）Compose | 发帖 | 原生；MVP 可不进主路径验收 |

**关键 empty / error / deny / offline：** 空流、首屏无网且无缓存、刷新失败仍保留陈旧流、帖 404/删除、401、推送目标不可达、通知权限拒绝（仍可从 App 内打开）。

### Out of scope

离线发帖/outbox、评论与 @、私信、视频/直播、关注推荐算法细项、Web/桌面、Watch、Hybrid H5 帖页、端到端加密、KMP 共享域、实时 WebSocket 必选（可用后续推送失效）。

---

## 2. Quantify — UX 预算 · `cn-mobile-ux-budget`

假设设备 / 网络：中档 Android（≥4GB）+ 老款 iPhone；无线电 4G 抖动。门控用 lab + 后续字段 p75。

| 预算 | 目标 | 强迫动作 |
|------|------|----------|
| Cold → 首页可交互 | ≤ **2.5s** mid-tier（有磁盘缓存目标 **≤1.5s** 可点列表） | 首屏只 hydrate 缓存 + shell；分析 / 推送 SDK **延后**；禁主线程同步大 JSON |
| 无缓存 Cold → 首屏内容 | ≤ **3.0s** 4G p75 出首屏行 | BFF 一跳；并行不瀑布；图片尺寸感知 decode |
| Feed 滚动 | ≥ **55fps** @ 代表性混排图文 | 虚拟列表；行简化；封面限宽高 decode |
| 打开帖 → 正文可读 | ≤ **300ms** 若 cache hit；miss ≤ **1.2s** 4G | 归一化 `post` 实体；详情 prefetch on press-in |
| 推送点开 → 帖可见 | 冷启路径计入 deferred；目标路由完成后 ≤ **首屏预算 + 1 RTT** | 耐久 deferred intent；详情与 feed 解耦加载 |
| 包体 Δ | 团队硬顶；图片/Lottie 进预算审计 | 禁无关 SDK 上关键路径 |
| 内存 | 低端浏览长流不 OOM | 图缓存 cap；gc 非活跃 query |

---

## 3. Compose — 导航与屏幕 · `cn-mobile-navigation` + `cn-mobile-screen-composition`

### 3.1 Shell / 目的地

**Tabs + 嵌套栈**（并行：刷流 vs 看自己）：

- Tab `Home` stack：`HomeFeed` → `PostDetail(postId)` →（可选）`Profile(userId)`  
- Tab `Me` stack：`Profile(me)` → `PostDetail(postId)`  
- 平行：`Login`（auth gate）；全局处理推送 / App Link → **优先落入 Home 栈的 `PostDetail`**，避免「找不到父上下文」

路由身份：`postId` / `userId` 进 path args；筛选/草稿不进路由。  
Feed 滚动位置：**client memory**（杀进程可丢）；分享/深链只带实体 id。

**Deep link / Push（一等公民）**

| 入口 | 形状 | 策略 |
|------|------|------|
| Universal / App Link | `https://{verified-host}/posts/{postId}` | Host/path allowlist；无 token/query 秘密 |
| 自定义 scheme（弱） | 仅 debug / 旧渠道；生产以 verified link 为准 | 防劫持 |
| Push payload | `{ "type":"post", "postId":"…" }`（data） | 解析后与 link **同一路由映射** |
| 冷启 + 需登录 | — | **Deferred intent** 持久到登录/session hydrate 完成再 `navigate` |
| 帖已删 / 无权限 | — | 落到 not-found / deny（`error-ux`），不卡在 splash |

```mermaid
flowchart TB
  Tabs[Tab Shell]
  Tabs --> HomeStack[Home Stack]
  Tabs --> MeStack[Me Stack]
  HomeStack --> Feed[HomeFeed]
  HomeStack --> DetailH[PostDetail postId]
  HomeStack --> ProfOther[Profile userId]
  MeStack --> ProfMe[Profile me]
  MeStack --> DetailM[PostDetail postId]
  Push[Push / App Link] -->|deferred if needed| DetailH
  Feed -->|push| DetailH
  DetailH -->|author| ProfOther
```

### 3.2 Feature islands

| Island | 拥有 | 不拥有 |
|--------|------|--------|
| HomeFeedIsland | feed 分页 query、下拉刷新、空/错态、行点击 | HTTP URL / wire；Tab chrome |
| PostDetailIsland | 按 `postId` 实体 query、媒体区、作者入口 | Shell 导航实现细节 |
| ProfileIsland | 资料 + 用户帖列表 query；me vs other 分支 | 鉴权结论（服务器说了算） |
| AuthIsland | 登录 UI、会话门闩提示 | 业务鉴权 |
| Shell | Tab chrome + outlet + 深链入口注册 | **禁止**拉 feed/post domain API |

Shell 只做 chrome + outlet；岛屿在数据 / 错误边界切开。

---

## 4. Compose — 状态归属 · `cn-mobile-client-state` + `cn-mobile-remote-state`

### 4.1 所有权切分（online-first + 读缓存）

| 数据 | 归属 | 寿命 |
|------|------|------|
| Tab 选中、sheet 开闭、按压缩态 | **Client**（local） | remount / 进程内 |
| Feed 滚动 offset | **Client**（memory） | 杀进程可丢 |
| `postId` / `userId` | **Route args** | 深链 / 返回栈可恢复 |
| 帖实体、作者摘要、profile | **Remote-state（归一化）** | 内存 + **disk-backed**；带 age |
| Feed 页（cursor page 文档） | **Remote-state（document/page cache）** | 页 key = cursor；命中后可 hydrate 行 ids |
| 会话 / me | **Remote-state** + secure token 存储 | SWR；401 清会话 |
| 点赞乐观标记（若 MVP 含） | 短暂 overlay；**权威在 mutation ACK** | 失败回滚；**非**第二份 GET 镜 |

**禁令：** 不要把 GET feed/post 抄进全局 Redux「方便读」——存 **ids**；实体从 remote cache 读。  
**离线类声明：** 仅为 **read-through cache**（`cn-mobile-offline-sync`：YAGNI outbox）；无网可看陈旧缓存，不可发帖当成功。

### 4.2 新鲜度（家族分治）

| 家族 | staleTime | resume / reconnect | disk |
|------|-----------|--------------------|------|
| `feed.home` 页 | **30–60s** | 前台若 stale → SWR（保留列表） | 冷启 hydrate 最近 1–2 页 |
| `post` 实体 | **2–5min**；打开详情强制若 age 过大则 refetch | 同 | 可缓存最近打开 |
| `profile` | **5min** | resume SWR | me 可盘；other 可选 |
| `session.me` | **5min** | resume | token 在 secure storage，非 prefs |

Mutation（后置点赞等）：`onSuccess` → `invalidate`/`setQuery` 对应 `post` + 必要时 feed 页中该 id 投影。

---

## 5. Compose — 接口交互层 / 网络 / BFF · `cn-mobile-networking`

| 决策 | 选择 |
|------|------|
| Facade | `FeedApi` — **唯一** 可拼 URL / 头 / 解 wire；island **禁止** HTTP |
| Wire → domain | 仅 facade 映射；cache 只存 domain / 归一化实体 |
| Edge | **Per-family BFF**（首页流 + 详情塑形）；会话仍 Direct |
| 为何 BFF | 首屏避免 author+media+post 瀑布；移动端瘦字段 |
| 运输 | 超时 + 有界重试 + jitter；`Retry-After`；key 变更取消；连通性感知暂停 |
| 错误信封 | `unauthenticated \| not_found \| forbidden \| validation \| unavailable \| rate_limited` |

### A. Edge API catalog

| op id | Method + path | kind | request (wire) | response (wire) | auth | notes |
|-------|---------------|------|----------------|-----------------|------|-------|
| `feed.home` | `GET /mobile/bff/home-feed` | query | `cursor?`, `limit?` | `{ items:[{ postId, author:{userId,displayName,avatarUrl}, text, coverUrl, createdAt, likeCount }], nextCursor }` | optional bearer | **首屏一 RTT**；已塑形 |
| `post.detail` | `GET /mobile/bff/posts/{postId}` | query | — | `{ post:{…}, author:{…}, media:[{url,w,h}] }` | optional / 私密帖要 bearer | 深链 / 详情主边 |
| `profile.get` | `GET /mobile/bff/profiles/{userId}` | query | `cursor?` | `{ user:{…}, posts:{ items:[{postId,…}], nextCursor } }` | optional | me 用 `me` 别名或同形 |
| `session.me` | `GET /v1/me` | query | — | `{ userId, displayName, avatarUrl }` | bearer | remote-state |
| `auth.refresh` | `POST /v1/auth/refresh` | mutation | `{ refreshToken }` | `{ accessToken, refreshToken? }` | refresh | 401 恢复；不经 UI |
| `post.like`（可选） | `POST /v1/posts/{postId}/likes` | mutation | `{ clientRequestId }` | `{ likeCount, liked }` | bearer | 在线写；幂等 id |

**不做（刻意）：** 客户端串 `GET /posts` + `GET /profiles/{id}` 拼首页；把定价/推荐资格塞进 BFF。

### B. Interaction map（TanStack 概念；不绑库）

| UI / 系统意图 | key（类 queryKey） | kind | fn → op | enabled | staleTime / refetch | onSuccess（invalidate / set） | UI SoT |
|---------------|-------------------|------|---------|---------|---------------------|------------------------------|--------|
| 冷启 / 打开首页 | `["feed","home", cursor]` | **query** | → `feed.home` | always（游客可） | 45s；`refetchOnResume` 若 stale | `set` page；**merge** posts/authors 归一化 | remote page + entities |
| 下拉刷新 | 同上 root cursor | **query** invalidate | → `feed.home` | online | 强制 network | 替换第一页；保留归一化合并 | 同上 |
| 触底加载 | `["feed","home", nextCursor]` | **query** | → `feed.home` | `!!nextCursor && online` | 同家族 | append 页；merge 实体 | 虚拟列表订 ids |
| 打开 / 深链详情 | `["post", postId]` | **query** | → `post.detail` | postId 非空 | 3min；优先 cache | `set` post+author | PostDetailIsland |
| 行 press-in prefetch | `["post", postId]` | **query** prefetch | → `post.detail` | online | 同 | 预热 cache | 详情 hit |
| 打开资料 | `["profile", userId]` | **query** | → `profile.get` | userId | 5min；resume SWR | set profile + merge posts | ProfileIsland |
| 会话头 | `["session","me"]` | **query** | → `session.me` | authed | 5m；resume | set | Me Tab / 门闩 |
| Token 将过期 / 401 | `["auth","refresh"]` | **mutation** | → `auth.refresh` | refresh 存在 | n/a | 换 access；失败 → Login + **保留 deferred post intent** | secure storage |
| 点赞（可选） | `["post","like", postId]` | **mutation** | → `post.like` | `online && authed` | n/a | `setQuery` post；feed 行投影更新 | 实体 cache；失败回滚 |

**对照 TanStack：** queryKey 与上表一致；`queryFn` 只进 `FeedApi`；`enabled` 管游客/离线；写后 `setQueryData` 优先于整页 refetch；分页 key 含 cursor；详情与 feed **共享** `postId` 实体 identity。

### C. 时序（主路径）

```text
冷启 → 读 disk feed 快照（若 age 可接受）→ 渲染 HomeFeed（可交互）
     → 延后 SDK → query ["feed","home"] SWR
点行 / Push → navigate PostDetail(postId)
            → cache hit 先画 → query ["post", id] 后台校验
无网 + 有盘 → 陈旧流 + 横幅；详情仅 cache / 否则 error
无网 + 无盘 → 首屏 offline empty + 重试
```

---

## 6. Compose — 离线类（轻量声明） · `cn-mobile-offline-sync`

| 实体族 | Offline class | 冲突策略 | 说明 |
|--------|---------------|----------|------|
| Feed / Post / Profile 读 | **Read-through cache only** | 无（借来的快照） | 产品文案禁止「离线可用完整社区」 |
| Like / 发帖 | **Online-only**（可选后置 mutation） | Server-wins | 无网禁用 CTA 或明确失败；**无 outbox** |

Pivot：若产品改为「地铁里也能写帖并保证送达」→ 升级 outbox + pending≠confirmed（另开设计），本 smoke 假设作废。

---

## 7. Compose — 生命周期 · `cn-mobile-app-lifecycle`

| 类 | 策略 |
|----|------|
| 冷启 | Hydrate disk remote cache → 首屏；同步 IO 禁上主线程 |
| 暖启 / resume | 按家族 staleTime **合并** refetch；防整树风暴 |
| 杀进程 | 接受滚动丢失；disk cache + age 保留；**deferred deep link 必须耐久** |
| Push / Link | 解析 → 持久 pending destination → session ready → 路由到 `PostDetail` |
| 后台 | **不承诺** 后台拉流；回前台再 SWR |
| 图片 / 视频预载 | 仅前几屏；受内存 cap |

**禁止：** 文案承诺「后台一直更新你的关注流」。

---

## 8. Compose — 错误 / 降级 UX · `cn-mobile-error-ux`

| 场景 | 呈现 | 恢复 |
|------|------|------|
| 无网 + 有缓存 | 全局非阻塞横幅「离线 · 显示上次内容」+ 陈旧流 | 自动；下拉待连通 |
| 无网 + 无缓存 | 首屏 offline empty | 重试 CTA |
| 刷新失败 | **Stale-with-warning**；保留列表 | 重试；有界 |
| 分页失败 | 列表底 inline error | 再试加载更多 |
| 帖 404 / 删除 | PostDetail 屏级 not-found | 回 feed |
| 403 私密帖 | deny + 登录/无权限说明 | Login 或返回 |
| 401 | 门闩写操作；浏览可继续（若产品允许） | Login；恢复 deferred 深链 |
| 通知权限拒绝 | 不挡浏览；设置引导可选 | 系统设置路径 |
| 可选面板失败 | 岛屿 boundary；主详情仍可读 | 单岛重试 |

**Empty ≠ error ≠ offline ≠ forbidden ≠ permission。**  
在线写：失败不得显示「已点赞到服务器」——乐观 UI 必须可回滚。

---

## 9. Compose — 性能要点 · `cn-mobile-runtime-perf`

- 冷启：延后分析 / 推送 / AB；先 shell + cache hydrate。  
- Feed：**虚拟列表**；行内禁重桥接；封面按单元格尺寸 decode。  
- JSON 解析 / 磁盘 hydrate：off UI thread（RN 侧合适的 runtime）。  
- Prefetch：`onPressIn` 详情；低命中率则关。  
- Resume：coalesce 与 staleTime，避免与滚动抢主线程。

---

## 10. Compose — 安全 · `cn-mobile-security`

| 面 | MVP 做法 |
|----|----------|
| Authz | 私密帖 / 写操作 **服务器强制**；隐藏 UI ≠ 授权 |
| Token | Access 短命；Refresh → **Keychain / Keystore**；禁明文 prefs / 日志 |
| Deep link | **Verified** App/Universal Links；host/path allowlist；**无秘密进 URL** |
| Push | payload 仅 `postId` 等公开 id；打开后再鉴权拉详情 |
| Binary | 无第三方私密 API key；仅 public origin |
| Pinning | MVP **不做**（消费社交）；金融级场景再评估 + 双 pin |
| Flags | 灰度 ≠ 授权（若后置 flags） |

---

## 11. Compose — 无障碍 · `cn-mobile-a11y`

关键旅程 VoiceOver / TalkBack 可独立完成：

1. 冷启后浏览首页流并打开一条帖  
2. 从帖进入作者资料再返回  
3. 从「模拟推送」落地详情（或设置内深链调试入口）并理解加载/失败状态  

要求：平台控件优先；行与图标按钮有 label（作者、赞、返回）；虚拟列表用稳定 **data-index / 实体 id** 语义，勿用 window 下标当身份；Dynamic Type 下流行不裁关键文案；错误礼貌通告；禁「仅滑动才能打开」——整行可激活。

---

## 12. Stress / Pivot · `cn-mobile-design`

**压力推演**

| 故障 | 表现 | 缓解 |
|------|------|------|
| 冷启 SDK 扎堆 | 超 2.5s | 延后；预算 owner |
| 磁盘陈旧当真相 | 用户以为最新 | age + 横幅；resume SWR |
| 推送丢 intent | 杀进程后落到首页 | 耐久 deferred destination |
| Resume 风暴 | 卡顿 / 源站尖峰 | staleTime + coalesce |
| 深链进错栈 | 无返回上下文 | 统一映射到 Home→Detail；可合成父级 |
| 大图 OOM | 低端杀进程 | decode 尺寸 + 缓存 cap |
| 乐观赞失败 | 信任破裂 | 回滚 + 明确错误 |
| BFF 变胖 | 资格/推荐规则进 BFF | 只聚合塑形；规则回 domain |

**Pivot 触发**

- 必须离线发帖 → 引入 outbox（推翻 online-only 写）  
- 视频为主 → 播放器 / 预载 / 包体预算重画  
- Web 与 App 形状严重分叉仍共用一 API → 保持 per-family BFF；反之若已 1 调用同形可 Direct  
- 实时强一致互动 → 推送失效或 WS mirror（`remote-state` realtime 选项）  
- 多团队共享域逻辑 → 再评估 KMP domain（非 CMP 必上）

---

## 13. Architecture diagram · `cn-mobile-architecture-diagram`

主视图：**状态 / 缓存所有权 + 深链入口**（非 logo 墙）。

```mermaid
flowchart LR
  subgraph UI["RN UI"]
    Shell[Tab Shell]
    FeedUI[HomeFeedIsland]
    DetailUI[PostDetailIsland]
    ProfUI[ProfileIsland]
  end

  subgraph Client["Client state"]
    Chrome[tab / sheets / scroll]
  end

  subgraph Remote["Remote state · disk+age"]
    Pages[feed page docs]
    Posts[(posts by id)]
    Profiles[(profiles by id)]
  end

  subgraph Edge["Edge · mobile BFF + auth"]
    Facade[FeedApi facade]
    FeedOp["query feed.home\nGET /mobile/bff/home-feed"]
    PostOp["query post.detail\nGET /mobile/bff/posts/id"]
    ProfOp["query profile.get\nGET /mobile/bff/profiles/id"]
    MeOp["query session.me"]
  end

  Push[Push / Universal Link] -->|deferred intent| DetailUI

  Shell --> FeedUI
  Shell --> ProfUI
  FeedUI --> Chrome
  FeedUI --> Pages
  FeedUI --> Posts
  DetailUI --> Posts
  ProfUI --> Profiles
  ProfUI --> Posts

  Pages -->|"key [feed,home,cursor]"| Facade
  Posts -->|"key [post,id]"| Facade
  Profiles -->|"key [profile,id]"| Facade
  Facade --> FeedOp
  Facade --> PostOp
  Facade --> ProfOp
  Facade --> MeOp
  FeedOp -->|merge entities| Posts
  PostOp --> Posts
  ProfOp --> Profiles
```

失败边界：详情 / 资料岛错误不炸首页列表；全局仅 offline / session banner。

---

## 14. Trade-offs · `cn-mobile-design`

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| RN 单代码库 | 双端一套 UI；社交叠代快 | 桥接/列表极端性能税 | 核心流帧率/包体连续不达标或强依赖平台级 UI |
| Online-first + disk 读缓存 | 冷启快；实现远简于 sync 引擎 | 无网不能可靠写入；陈旧风险 | 地铁写帖成 P0 → outbox |
| Tabs + Home/Me 嵌套栈 | 刷流与资料并行 | 跨 Tab 返回直觉要训 | 仅线性 3 屏可降单栈 |
| Per-family BFF（feed/detail/profile） | 首屏 1 RTT；瘦载荷 | 多一跳与 BFF 运维 | 已单资源同形且 RTT 够 → Direct |
| 归一化 post 缓存 + 页文档 | 列表/详情/深链共享实体 | key/失效纪律 | 团队无法维持 key → 收敛文档缓存并接受重复 |
| Verified Links + 耐久 deferred | 推送冷启可继续到帖 | 实现与测试成本 | 深链占比极低可弱化；丢链率高必须坚持耐久 |
| 延后非关键 SDK | 冷启预算 | 早期遥测不全 | 崩溃率逼门控 → 最小 crash SDK 可上关键路径 |
| 无 pinning（MVP） | 少证书轮转事故 | MITM 面略大 | 威胁升至高价值账户/支付 → 选择性 pin |

---

## 15. Weakest point · `cn-mobile-design`

**推送 / 深链冷启竞态与陈旧缓存叠加：** deferred intent 若在 session hydrate 前丢失，或磁盘 feed/详情 age 过大却被当成「已到达最新帖」，会先于列表帧率出问题——用户从通知进来却落到首页或过期正文，信任事故早于纯性能崩坏。

---

## 16. Skills composed · `cn-mobile-design`

`cn-mobile-requirements-scoping` · `cn-mobile-ux-budget` · `cn-mobile-navigation` · `cn-mobile-screen-composition` · `cn-mobile-client-state` · `cn-mobile-remote-state` · `cn-mobile-networking` · `cn-mobile-offline-sync`（仅声明 read-cache class） · `cn-mobile-app-lifecycle` · `cn-mobile-error-ux` · `cn-mobile-runtime-perf` · `cn-mobile-security` · `cn-mobile-a11y` · `cn-mobile-architecture-diagram`

未编入（MVP 明确不需要）：`cn-mobile-hybrid-webview` · `cn-mobile-feature-flags` · `cn-mobile-observability`（上线前应补冷启 RUM、深链成功率、deferred 丢链率、feed 错误分类）· `cn-mobile-scaling-evolution`
