# 鲜到家 C 端前端设计

> 编排：`cn-frontend-design` · 栈默认：Next.js App Router · React  
> 状态：settled（MVP）

## 1. Clarify — 范围与假设 · `cn-fe-requirements-scoping`

**一句话：** 面向普通消费者的生鲜电商小站——浏览特价/分类 → 筛选加购 → 选地址与时段结算 → 查订单。

| 项 | 假设 |
|----|------|
| 客户端 | 移动优先响应式 Web（非小程序壳 / 非原生 App） |
| 语言 | zh-CN 单语 |
| 登录 | 访客可加购；结算、订单、「猜你喜欢」需登录 |
| 配送 | 城市/地址圈决定可售与时段；`zoneId` 进服务端请求，不进公开 URL 密钥 |
| 团队 | 1 个 FE 小队 → **不上微前端** |
| SEO | 列表与 PDP 可被收录：标题 / 主图 / 价格出现在首屏 HTML |

### MVP 能力（2–4）

1. **逛与发现：** 首页今日特价 + 分类入口  
2. **找货：** 分类/搜索列表（品类、配送时段、仅看有货、排序）  
3. **决策加购：** PDP 图文 / 规格 / 库存 + 加购  
4. **成交与履约查询：** 购物车 → 结算；「我的」订单列表 / 详情  

### MVP 屏幕

| 路由 | 用途 |
|------|------|
| `/` | 首页：特价 + 分类入口 |
| `/c/[slug]` | 分类列表 |
| `/search` | 搜索列表 |
| `/p/[skuId]` | 商品详情 PDP |
| `/cart` | 购物车 |
| `/checkout` | 结算（地址、配送时段、支付） |
| `/me` | 我的 |
| `/orders` | 订单列表 |
| `/orders/[id]` | 订单详情 |
| `/login` | 登录 |

**关键 empty / error / deny：** 无货、空车、未登录结算、订单 403/404、支付失败可重试。

### Out of scope

微前端、管理后台、原生 App / 小程序壳、离线 PWA 全量、多语言、实时聊天客服。

---

## 2. Quantify — UX 预算 · `cn-fe-ux-budget`

假设设备 / 网络：国内中档 Android + 4G。门控用 **p75 字段**（有 RUM 后以字段为准）。

| 预算 | 目标 | 强迫动作 |
|------|------|----------|
| LCP（首页 / 列表 / PDP） | ≤ 2.5s | RSC 首屏 HTML 含标题 / 主图 / 价格；LCP 图不可 `loading="lazy"` |
| INP（筛选、加购、步进器） | ≤ 200ms | 支付 / 推荐 SDK 离关键路径；handler 短任务 |
| CLS | ≤ 0.1 | 图定宽高；骨架几何对齐；岛屿预留高度 |
| 关键路由 JS | ≤ ~250KB gz（首页 / PDP） | 路由拆分；结算 / 支付后置 |
| 库存 API p95 | ≤ 300ms（加购前） | 并行拉取；短 stale；失败降级提示 |

---

## 3. Compose — 架构 · `cn-frontend-design`

### 3.1 路由与布局 · `cn-fe-routing` + `cn-fe-architecture-diagram`

```mermaid
flowchart TB
  Root[app_layout]
  Shop["shop_shell_bottom_nav"]
  CheckoutShell["checkout_thin_shell"]
  Account["account_auth_gate"]
  Root --> Shop
  Root --> CheckoutShell
  Root --> Account
  Shop --> Home["/"]
  Shop --> Category["/c/slug"]
  Shop --> Search["/search"]
  Shop --> Pdp["/p/skuId"]
  Shop --> Cart["/cart"]
  CheckoutShell --> Checkout["/checkout"]
  Account --> Me["/me"]
  Account --> Orders["/orders"]
  Account --> OrderDetail["/orders/id"]
  Pdp --> RecIsland["GuessYouLike_client_island"]
```

**约定：**

- **路径身份：** `/p/[skuId]`、`/orders/[id]`、`/c/[slug]`
- **Query 可分享状态：** `cat`、`slot`、`inStock`、`sort`、`q`、分页 `page` / cursor
- **布局组：** `(shop)` 底栏；`(checkout)` 精简壳；`(account)` 乐观登录跳转（Proxy / Middleware），**权威鉴权在 DAL / API**
- **SEO：** 列表 / PDP 可索引 HTML（title、主图、价格在首响）；「猜你喜欢」仅登录后客户端岛屿，不进公开首屏索引内容；个性化 HTML **不** CDN 公开缓存

### 3.2 视图组合（feature islands） · `cn-fe-view-composition`

| 岛 | 职责 | 错误边界 |
|----|------|----------|
| `catalog` | 首页特价、分类、搜索列表、PDP 主内容 | 列表 / PDP 分区 skeleton + retry |
| `cart` | 购物车行、数量、角标 | 空车 / 行级失败 inline |
| `checkout` | 地址、时段、支付 | 支付失败可重试；idempotency |
| `orders` | 订单列表 / 详情 | 403 deny、404 not-found |
| `recommend` | 「猜你喜欢」 | 独立 Error Boundary；失败降级隐藏 |

页面默认 **page-local**；≥3 处相同行为再抽设计系统 primitive。功能按业务垂直切目录，不上微前端。

建议目录（单仓模块化）：

```text
app/
  (shop)/...
  (checkout)/...
  (account)/...
features/
  catalog/
  cart/
  checkout/
  orders/
  recommend/
```

### 3.3 状态归属 · `cn-fe-client-state` + `cn-fe-server-state`

| 层 | 放什么 | 不放什么 |
|----|--------|----------|
| URL | 筛选 / 排序 / 分页 / 搜索词 | token、PII |
| Client | 抽屉开合、表单草稿、选中规格 id、访客车 `[{skuId, qty}]` | 商品 / 订单 DTO 快照 |
| Server cache | 商品、库存、购物车、订单、推荐（登录后） | 把 Query 结果再抄进 Zustand |

**所有权纪律：** Client 只存 **ids**；实体从 server cache 读。禁止 `setState(query.data)` 镜像进全局 client store。

### 3.4 数据获取与新鲜度 · `cn-fe-data-fetching` + `cn-fe-server-state`

| 数据族 | 首屏 | 客户端新鲜度 | 变异后 |
|--------|------|--------------|--------|
| 公开目录（列表 / PDP 文案价图） | RSC / 服务端 fetch → HTML | Query hydrate / `initialData` | 发布侧失效或短 CDN TTL |
| 库存 | 服务端并行拼进 PDP；列表可带摘要 | `staleTime` ~15–30s + focus refetch | invalidate `stock` + `cart` |
| 购物车 | 登录后服务端；访客本地 id/qty | Query（登录）/ 本地派生展示 | 加购精确 invalidate |
| 订单 | 账号区服务端 | Query；详情按 id | 下单后 invalidate 列表 |
| 猜你喜欢 | **不**进公开 HTML | 登录后 on-demand + 近视口 mount | 失败隐藏；kill switch |

- **列表加载梯：** cursor / 分页优先（SEO + 有界 payload）；无限流仅搜索 feed 且预留高度  
- **聚合：** Next 服务端并行拼 PDP（商品 + 库存 + 时段）；规则仍在领域 API，避免早期 BFF 上帝服务  
- **加购：** 优先精确 invalidate；乐观 UI 必须带 rollback（见 error-ux）

### 3.5 状态所有权图 · `cn-fe-architecture-diagram`

```mermaid
flowchart LR
  URL["URL_filters_sort_page"]
  Client["Client_UI_ids_guest_cart"]
  RSC["RSC_public_HTML"]
  Query["TanStack_Query_cache"]
  API["Domain_APIs"]
  URL --> RSC
  RSC -->|"hydrate_initialData"| Query
  Client -->|"skuId_qty_only"| Query
  Query -->|"fetch_invalidate"| API
  RSC -->|"server_parallel"| API
```

### 3.6 渲染 / 错误 / a11y / 安全 · `cn-fe-rendering-perf` + `cn-fe-error-ux` + `cn-fe-a11y` + `cn-fe-web-security`

- **LCP：** PDP 主图在初始 HTML 可发现 + `fetchpriority="high"`；折叠下推荐 / 评价 lazy island  
- **Error UX：** 列表 / 车 / 订单分区 skeleton + inline retry；推荐独立 Boundary；支付冲突 idempotency + 明确重试文案；MVP **不做**全量离线  
- **a11y：** 原生控件优先；结算表单标签与错误关联；加购 live region；尊重 `prefers-reduced-motion`  
- **安全：** 会话 `HttpOnly` / `Secure` / `SameSite`；订单 / 结算 / 支付 **服务端鉴权**；无密钥进 `NEXT_PUBLIC_*`；CSP Report-Only → Enforce；`returnTo` 同源相对路径白名单  

### 3.7 可观测与 Feature Flags · `cn-fe-observability` + `cn-fe-feature-flags`

- **RUM：** 按路由打 LCP / INP / CLS；错误监控带 release SHA  
- **旅程标记：** PDP 加购、结算提交、支付结果  
- **Flags：** 推荐岛 kill switch、支付渠道 release flag；**不是**权限；敏感分支服务端求值  

---

## 4. 库存 / CDN / 缓存边界（压力关键） · `cn-fe-scaling-evolution` + `cn-fe-server-state`

公开目录要快，库存要真——两套时钟，禁止混用一层缓存「通吃」。

| 层 | 存什么 | 谁负责失效 | 禁止 |
|----|--------|------------|------|
| **Fingerprinted 静态** | hashed JS / CSS / 图 | 构建换 URL；`immutable` 长 TTL | 可变 `/app.js` 无指纹长缓存 |
| **CDN / edge HTML** | **无 Cookie** 的公开列表 / PDP 壳（标题、主图、标价文案） | `s-maxage` / purge；短 TTL | `Set-Cookie` 个性化页当 public；把用户推荐写进可共享 HTML |
| **App server-state（Query）** | 库存、车、订单、登录后推荐 | key + mutation invalidate；库存短 stale | 把 Query DTO 抄进 Zustand |
| **RSC 服务端 fetch** | 首屏拼装 | 与公开目录 TTL 对齐；库存请求 **no-store** 或极短 cache | 用「整页 ISR 一小时」缓存带库存的 HTML |
| **访客车（local）** | `skuId` + `qty` | 登录合并进服务端车；登出策略产品定 | 把价格 / 库存快照持久进 localStorage 当真相 |

**运行时规则：**

1. 爬虫与匿名首屏：只依赖可共享目录快照 → 满足「标题 / 主图 / 价格在 HTML」。  
2. 加购 / 结算前：库存以短新鲜度 + 服务端强校验为准；列表「有货」可为近似，**下单路径必须再验**。  
3. 「猜你喜欢」：登录后客户端拉；失败降级；永不进入公开 CDN HTML。  
4. Proxy / Middleware 只做乐观登录跳转；读写鉴权在 API / Server Action。

**大促压力预期：** 最先坏的是「列表有货、加购无货」或误把个性化页缓存成公开页——用上表分层，而不是加一层「万能 CDN」。

---

## 5. Trade-offs — 决策表 · `cn-frontend-design`（TRADEOFF-FRAMEWORK）

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Next App Router 单体 + feature 目录 | SEO / RSC；单小队交付快；无 MF 税 | 长期单仓合并压力 | ≥2 小队发布互堵或需独立栈 → 先包拆分 / zones，再谈 runtime MF |
| 列表 / PDP RSC 公开 HTML；推荐客户端岛屿 | 收录标题 / 主图 / 价格；个性化不污染索引 | 登录前后首屏略异；推荐晚到 | 个性化进 HTML 且需缓存 → 必须按用户隔离 / noindex，否则 SEO 稀释 |
| 筛选 / 排序进 URL；车草稿 / 访客车本地 | 分享 / 刷新 / 返回正确；车跨页 | URL 变长；访客车多端不同步 | 访客车要多端一致 → 匿名服务端车；密钥永不进 URL |
| Query 管远程；Zustand / 本地只管 UI + id | 新鲜度 / 失效清晰；无双缓存 | 纪律成本 | 出现「Query→Zustand 镜像」或库存长期假有货 → 收紧 staleTime / 失效图 |
| 库存短新鲜度；推荐失败降级 | 生鲜可信；主路径可成交 | 焦点刷新流量 | 库存错误率↑或超卖投诉 → 加购前强校验 + 更短 stale / 乐观锁 |
| 支付 / 统计 facade；CSP 渐进 | 保 INP / LCP；控 XSS 面 | 第三方接入变慢 | 字段 INP / LCP 回归或 CSP 违规打满 → 砍脚本或改 SSR nonce |
| 公开 CDN 只缓存无 Cookie 目录；库存 no-store / 短 TTL | SEO 与真相分离 | 多一层缓存所有权要文档化 | 误缓存个性化或超卖上升 → 立刻缩 HTML cache、强制加购前校验 |

---

## 6. Stress — 最弱点 · `cn-frontend-design` + `cn-fe-error-ux`

**最弱点：** 库存新鲜度与 CDN / RSC 缓存若边界不清，大促时会先出现「列表有货、加购无货」或错误缓存个性化页。公开 HTML 只缓存无 Cookie 的目录快照；库存与车以短 TTL + 变异失效为准，下单路径服务端再验。

其他需演练的失败：

| 故障 | 期望降级 |
|------|----------|
| 推荐 API 挂 | 岛隐藏；PDP 可买 |
| 支付渠道超时 | 明确重试 + idempotency；不重复扣款 UI |
| 会话过期 | 全局提示 → 登录；车草稿不丢（访客本地 / 合并策略） |
| 列表筛选 API 429 | 退避；保留上次结果或空态 + 不可连点 |

---

## 7. Pivot — 10× 演进触发 · `cn-fe-scaling-evolution`

按 `cn-fe-scaling-evolution` 梯子，**默认停在第 1–2 档**（单应用清晰目录 + import 边界 + 路由拆包）。

| 信号（可证伪） | 下一档动作 | 仍不做 |
|----------------|------------|--------|
| 关键路由 JS 持续 >250KB gz 或 LCP p75 破线 | 加重路由 / 岛拆分；砍第三方 | 为了「更快」上 MF |
| 库存投诉 / 超卖可观测上升 | 缩短 stale；加购前强校验；缩公开 HTML 中库存摘要 | 把库存塞进长 TTL CDN HTML |
| 访客车丢单成为客诉主题 | 匿名服务端车 | 把完整商品 DTO 持久在 client |
| ≥2 FE 小队、发布互相阻塞（有冲突计数） | 包拆分 → path zones | 第一天 runtime Module Federation |
| 需独立发布列车或异栈遗留迁入 | zones / 服务端片段合成评估 | 用 MF 当 LCP 优化手段 |

**失效假设清单（约束一变只重画受影响块）：**

- 「单小队」不再成立 → 重画模块边界与发布，不重画 SEO 首屏策略  
- 「访客可加购」改为强制登录 → 简化 client 车，收紧 Proxy 门闸  
- 必须小程序双端 → 导航 / 壳层 pivot；目录 SEO 策略仅保留 H5  

---

## 8. Skills composed · `cn-frontend-design`（answer contract）

`cn-frontend-design`、`cn-fe-requirements-scoping`、`cn-fe-ux-budget`、`cn-fe-routing`、`cn-fe-view-composition`、`cn-fe-client-state`、`cn-fe-server-state`、`cn-fe-data-fetching`、`cn-fe-rendering-perf`、`cn-fe-error-ux`、`cn-fe-a11y`、`cn-fe-web-security`、`cn-fe-observability`、`cn-fe-feature-flags`、`cn-fe-scaling-evolution`、`cn-fe-architecture-diagram`
