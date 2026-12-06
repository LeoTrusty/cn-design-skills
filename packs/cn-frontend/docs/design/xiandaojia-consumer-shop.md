# 鲜到家 · C 端生鲜电商小站设计定稿

> 编排：`cn-frontend-design` · 交付形状假设：**Next.js App Router** 单应用（React）  
> 状态：settled（MVP）  
> 提示词：生鲜电商「鲜到家」— 首页特价+分类、列表筛选排序、PDP、购物车结算、我的订单；列表/PDP SEO 首屏 HTML；登录后猜你喜欢；1 FE 小队，不上微前端

---

## 1. Clarify — 范围与假设 · `cn-fe-requirements-scoping`

**一句话：** 面向普通消费者的生鲜电商小站——用户尽快看到今日特价与分类入口，按筛选浏览可收录的商品列表，打开可收录的 PDP 加购，走完购物车→结算（地址、配送时段、支付），并在「我的」查看订单；登录后首页/相关位出现「猜你喜欢」。

| 项 | 假设（写明后继续） |
|----|-------------------|
| 客户端 | 移动 Web 优先 + 桌面可用；**无**原生 App / 小程序（MVP） |
| 交付形状 | **Next.js App Router** 单 repo 单 deploy；**无** microfrontends / multi-zones |
| 账号 | 浏览首页/分类/搜索/PDP **游客可**；加购可游客（本地车）或登录同步；结算 / 订单 / 猜你喜欢需登录 |
| 内容 | 标品 SKU（主图、多图、规格、库存、价）；不做直播带货、社交评论、会员体系细则 |
| 数据新鲜度 | 价格/库存 **秒～分钟级**（SWR）；公共 SEO 壳可 ISR；个性化 **client / noindex** |
| 权限 | 订单/地址仅本人；Edge 乐观会话检查；**权威 authz 在 DAL / mutation** |
| 支付 | 跳转或嵌入第三方收银台；本站只拿支付意图与回跳状态（细节属后端） |
| 团队 | **1 个 FE 小队** → 模块化单体；不上 MF |

### MVP 能力（2–4）

1. **逛购主路径：** 首页（今日特价 + 分类入口）→ 分类/搜索列表（筛选+排序）→ PDP 加购  
2. **成交路径：** 购物车 → 结算（地址、配送时段、支付）→ 下单成功  
3. **售后可见：** 「我的」订单列表 + 订单详情  
4. **收录 + 个性：** 列表/PDP 首屏 HTML 含标题/主图/价格；登录后「猜你喜欢」区块

### MVP 屏幕

| 目的地 | 用途 | 形态 / 收录 |
|--------|------|-------------|
| Home `/` | 今日特价 + 分类入口 +（登录）猜你喜欢 | SSR/ISR 公共壳；猜你喜欢 client |
| PLP `/c/[slug]`、`/search` | 筛选（品类、配送时段、仅有货）+ 排序 + 列表 | SSR/ISR；筛选进 query |
| PDP `/p/[skuId]` | 图文、规格、库存、加购 | SSR/ISR；标题/主图/价格在首屏 HTML |
| Cart `/cart` | 购物车 | CSR 为主（私有） |
| Checkout `/checkout` | 地址、配送时段、支付 | 登录门；CSR/SSR shell |
| Orders `/me/orders`、`/me/orders/[id]` | 订单列表 / 详情 | 登录门；noindex |
| Login `/login` | 鉴权 | public；`from` 同域相对路径 |

**关键 empty / error / deny：** 空列表、无库存、SKU 404、401 结算、支付回跳失败、地址空、筛选无结果、猜你喜欢失败（降级不挡首页）、离线横幅（scoped，非完整离线购物）。

### Out of scope

微前端 / multi-zones、原生/小程序、后台运营端、直播、完整会员积分、实时库存 WebSocket 必选、Service Worker 离线结算、国际化多 locale SEO（MVP 单语中文）、把猜你喜欢打进可收录 HTML。

### 交付轨道

- **行为/契约：** AC（加购、筛选 URL、下单、订单可见）+ Edge catalog + 关键路径测试  
- **视觉：** 无设计稿则跳过 visual track；行为 TDD 不堵在「先画完所有 UI」

---

## 2. Quantify — UX 预算 · `cn-fe-ux-budget`

假设：中档 Android 4G p75（字段门控优先；lab 复现）。产品类 = **内容/电商浏览 + 短认证漏斗**。

| 预算 | 目标 | 强迫动作 |
|------|------|----------|
| LCP p75（Home / PLP / PDP） | ≤ **2.5s** | 公共壳 SSR/ISR；LCP 主图 **HTML 可发现**；`fetchpriority=high`；**禁止** lazy LCP；关键 CSS 内联/切面 |
| INP p75（筛选、加购、结算点按） | ≤ **200ms** | 筛选项进 URL 防整页重算瀑布；加购乐观仅在 server-cache；第三方支付/统计 **facade 延后** |
| CLS p75 | ≤ **0.1** | 图宽高/aspect-ratio；骨架几何对齐；猜你喜欢 **预留槽位** |
| 关键路由 JS（gz） | Home/PDP ≤ **~250–300KB** 首包目标 | 路由拆分；结算/支付岛 lazy；禁 MF「优化 LCP」 |
| PDP 首字节→可读价 | 首屏 HTML 已含价 | 价不进仅 CSR fetch |
| 关键 API p95 | Home 聚合 ≤ **300ms**；PDP ≤ **200ms**；加购 mutation ≤ **400ms** | BFF/RSC join；库存价勿串水fall |
| Preconnect | ≤ 2–4（自源 + 图 CDN） | 禁止 spray |

---

## 3. Compose — 路由与信息架构 · `cn-fe-routing`

### 3.1 Layout 树（App Router）

```text
app/
  layout.tsx                 # 全局 chrome：顶栏、底栏 Tab（首页/分类/购物车/我的）
  (shop)/
    page.tsx                 # Home
    c/[slug]/page.tsx        # 品类 PLP
    search/page.tsx          # 搜索 PLP
    p/[skuId]/page.tsx       # PDP
  (commerce)/
    cart/page.tsx
    checkout/page.tsx        # 需登录
  (account)/
    me/orders/page.tsx
    me/orders/[id]/page.tsx
  login/page.tsx
```

| 状态 | 放哪 |
|------|------|
| SKU / 订单 / 品类身份 | **path**（`/p/[skuId]`、`/me/orders/[id]`、`/c/[slug]`） |
| 筛选、排序、分页 | **query**（`category`、`slot`、`inStock=1`、`sort`、`page` 或 `cursor`） |
| 购物车抽屉是否打开、规格弹层 | **client**（非分享） |
| 结算步骤（若多步） | 优先 **query `step=`** 或单页分区；敏感支付态不进 URL |

### 3.2 收录 vs 私有

| 路由 | 首屏 | robots / 备注 |
|------|------|----------------|
| Home / PLP / PDP | **Indexable HTML**：标题、主图、价格在响应里 | self-canonical；真实 **404**（`not-found`） |
| Cart / Checkout / Me | 私有壳 | `noindex`；未登录 **redirect** → `/login?from=`（同域相对） |
| 「猜你喜欢」 | **不进**可收录 HTML 主体 | client island；失败降级 |

**拒绝：** rewrite 把未登录 `/me/*` 伪装成登录页（soft-404）；把个性化 HTML 当公共索引页。

### 3.3 Auth 边界

- Edge / Proxy：**乐观** cookie 检查；matcher 排除 `_next/static`、图片、public  
- 登录 bounce：**redirect**（非 rewrite）；`from` allowlist 同域相对路径  
- 写操作 / 读订单：**DAL / Server Action / BFF** 权威鉴权  

### 3.4 Scroll

文档滚动默认 **auto restore**；PLP 若虚拟列表 → 该列表 **manual** restore（内容高度就绪后再还原）。

---

## 4. Compose — 视图组合 · `cn-fe-view-composition`

| 岛屿 | 归属 | 说明 |
|------|------|------|
| `AppShell` | layout | 导航 chrome；**不**拉业务列表 |
| `HomeDealsIsland` | Home | 今日特价（SSR 数据） |
| `CategoryEntryIsland` | Home | 分类入口 |
| `GuessYouLikeIsland` | Home（登录） | **lazy-mount / client**；预留高度；错误 boundary 隔离 |
| `PlpFiltersIsland` | PLP | 筛选项写 URL；与列表同屏 |
| `ProductGridIsland` | PLP | 卡片列表；分页/load-more |
| `PdpGalleryIsland` / `PdpBuyBoxIsland` | PDP | 图文 SSR；规格/加购交互 client hydrate |
| `CartIsland` / `CheckoutIsland` | commerce | 地址、时段、支付 CTA |
| `OrderListIsland` / `OrderDetailIsland` | me | 订单 |

**默认 page-local**；≥3 处复用（商品卡、价签、库存徽标）再升 DS 原语。  
**垂直切片交付：**（1）逛购 SEO 壳+列表+PDP （2）车→结算 （3）订单 （4）猜你喜欢。  
**1 FE 小队：** feature 目录边界 + import lint；**不上** runtime MF。

---

## 5. Compose — 状态归属 · `cn-fe-client-state` + `cn-fe-server-state`

### 三层提醒

URL（可分享 UI）→ client（短暂 chrome）→ server cache（API 真相）。**禁止** `useEffect(() => setStore(query.data))` 镜像。

### Client state（UI 拥有）

| 字段 | 家 |
|------|-----|
| 规格弹层开闭、选中规格 **id** | local / 轻量 store |
| 加购 toast、结算表单 dirty | local |
| 主题/底栏（若有） | 极少变广播 |
| 游客车 **skuId + qty**（未登录） | persisted client（配额小）；登录后 **merge mutation** 上云，以服务端车为准 |

实体对象（商品、订单行）**不**进 Zustand——只存 id，读 Query/RSC cache。

### Server state（借来的快照）

| 家族 | 形态 | staleTime（起点） | 备注 |
|------|------|-------------------|------|
| Home deals / 分类树 | document + 归一化 sku | 1–5 min；ISR 再缓存 HTML | SEO 壳 |
| PLP page | page doc（ids）+ sku 实体 | 30–60s；focus refetch | key 含筛选 query |
| PDP sku | 归一化 by `skuId` | 30s 价库存；描述可更长 | SSR dehydrate → hydrate |
| Cart | 用户车文档 | 0–15s；mutation 后 set/invalidate | 权威在服务端（登录后） |
| Checkout 地址/时段 | query | 地址 5min；时段 1min | |
| Orders | list + detail | list 60s；detail 30s | |
| GuessYouLike | **仅 client query** | 2–5 min；`enabled: authed` | 不进索引 HTML |

**SSR/RSC：** 公共页 `dehydrate` → 每请求 QueryClient；**禁止**跨用户单例 cache。

---

## 6. Compose — 接口交互层 / 数据获取 · `cn-fe-data-fetching`（+ `cn-fe-server-state` keys）

| 决策 | 选择 |
|------|------|
| Facade | `ShopApi` — **唯一**拼 URL/头/解 wire；View **禁止**裸 `fetch` |
| Wire → domain | 仅 facade；cache 存 domain / 归一化 |
| Edge | **RSC/loader-join 拼公共首屏** + 轻量 **per-family BFF**（`/web/bff/*`）给车/结算/猜你喜欢；领域定价/库存权威仍在 domain |
| 列表加载阶梯 | PLP：**cursor/页码分页**（SEO/分享）为主；可选 load-more；默认不做无限瀑布（收录与页脚） |
| 竞态 | 筛选 key 变即 abort；搜索输入 debounce |

### A. Edge API catalog

| op id | Method + path | kind | request (wire) | response (wire) | auth | notes |
|-------|---------------|------|----------------|-----------------|------|-------|
| `home.shell` | `GET /web/bff/home` | loader-join / query | — | `{ deals:[{skuId,title,price,imageUrl,…}], categories:[{slug,name,icon}] }` | optional | 首屏 1 RTT；**不含**猜你喜欢 |
| `plp.search` | `GET /web/bff/plp` | query | `slug?` `q?` `slot?` `inStock?` `sort?` `cursor?` | `{ items:[{skuId,title,price,imageUrl,inStock}], nextCursor, facets? }` | optional | 与 URL query 对齐 |
| `pdp.get` | `GET /web/bff/pdp/{skuId}` | query | — | `{ sku:{skuId,title,price,images[],specs[],stock,descHtml?} }` | optional | SEO 主边；图含 w/h |
| `recs.guess` | `GET /web/bff/recs/guess` | query | `limit?` | `{ items:[{skuId,…}] }` | bearer | **仅登录**；client |
| `cart.get` | `GET /web/bff/cart` | query | — | `{ lines:[{skuId,qty,price,title,imageUrl}] }` | bearer | |
| `cart.upsert` | `POST /web/bff/cart/lines` | mutation | `{ skuId, qty, clientRequestId }` | `{ cart }` | bearer / guest-token | 幂等 id |
| `cart.merge` | `POST /web/bff/cart/merge` | mutation | `{ guestLines:[{skuId,qty}] }` | `{ cart }` | bearer | 登录后合并 |
| `checkout.quote` | `POST /web/bff/checkout/quote` | mutation | `{ addressId, slotId, cartVersion }` | `{ payable, fees, slot }` | bearer | |
| `checkout.place` | `POST /web/bff/checkout/place` | mutation | `{ addressId, slotId, payChannel, idempotencyKey }` | `{ orderId, payRedirectUrl? }` | bearer | **勿盲重试** |
| `address.list` | `GET /web/bff/addresses` | query | — | `{ items:[…] }` | bearer | |
| `slot.list` | `GET /web/bff/slots` | query | `addressId` | `{ items:[{slotId,label,available}] }` | bearer | |
| `orders.list` | `GET /web/bff/orders` | query | `cursor?` | `{ items:[…], nextCursor }` | bearer | |
| `orders.get` | `GET /web/bff/orders/{orderId}` | query | — | `{ order:{…, lines:[] } }` | bearer | |
| `session.me` | `GET /v1/me` | query | — | `{ userId, displayName }` | bearer | Direct OK |

**刻意不做：** 客户端串 `GET /skus` + `/prices` + `/stock` 拼 PDP；BFF 内嵌定价/资格规则脑；把 `recs.guess` 塞进 `home.shell` 可缓存 HTML。

### B. Interaction map

| UI / 系统意图 | key（类 queryKey） | kind | fn → op | enabled | staleTime / refetch | onSuccess（invalidate / set） | UI SoT |
|---------------|-------------------|------|---------|---------|---------------------|------------------------------|--------|
| RSC Home 首屏 | `["home","shell"]` | query / loader-join | → `home.shell` | always | 2min；ISR HTML | dehydrate → hydrate `initialData` | HomeDeals + Category |
| 打开 PLP / 改筛选 | `["plp", filters]` | query | → `plp.search` | always | 45s；focus 若 stale | set page；merge sku 实体 | ProductGrid |
| 打开 PDP | `["pdp", skuId]` | query | → `pdp.get` | skuId | 30s 价库；focus | set sku | PdpBuyBox / Gallery |
| 列表行 hover prefetch | `["pdp", skuId]` | prefetch | → `pdp.get` | online | 同 | 预热 | 详情 hit |
| 猜你喜欢 | `["recs","guess"]` | query | → `recs.guess` | **authed** | 3min | set | GuessYouLikeIsland |
| 读购物车 | `["cart"]` | query | → `cart.get` | authed \|\| guestToken | 10s | set | CartIsland |
| 加购 / 改数量 | `["cart","upsert"]` | mutation | → `cart.upsert` | online | n/a | **setQuery** `["cart"]`；可选 invalidate plp 库存投影 | cart cache；失败回滚 qty |
| 登录合并车 | `["cart","merge"]` | mutation | → `cart.merge` | authed && guestLines | n/a | set `["cart"]`；清 guest persist | cart |
| 报价 | `["checkout","quote", addr, slot]` | mutation/query | → `checkout.quote` | checkout 页 | 短 | set quote 草稿（server cache 或 mutation data） | Checkout |
| 下单 | `["checkout","place"]` | mutation | → `checkout.place` | authed && quote ok | n/a | invalidate `["cart"]`,`["orders"]`；跳转 pay/成功页 | 订单 id |
| 地址列表 | `["addresses"]` | query | → `address.list` | authed | 5min | set | Checkout |
| 配送时段 | `["slots", addressId]` | query | → `slot.list` | !!addressId | 1min | set | Checkout |
| 订单列表 | `["orders","list", cursor]` | query | → `orders.list` | authed | 60s | set | OrderList |
| 订单详情 | `["orders", orderId]` | query | → `orders.get` | authed && id | 30s | set | OrderDetail |
| 会话 | `["session","me"]` | query | → `session.me` | cookie 暗示登录 | 5min | set；401 → 清会话 | Shell / 门闩 |

**对照 TanStack：** 上表 key 与 `cn-fe-server-state` 共用；`queryFn` 只经 `ShopApi`；SSR 行写明 hydrate；mutation 写清 blast radius。

### C. 时序（主路径）

```text
爬虫/首访 PDP → RSC/ISR HTML（title + LCP img + price）→ hydrate → Query 接管新鲜度
登录用户 Home → 同公共壳 → 视口附近 mount GuessYouLike → ["recs","guess"]
加购 → mutation cart.upsert → setQuery cart → 角标派生自 cart（非第二份 store）
结算 → quote → place(idempotencyKey) → redirect 支付 → 回跳订单详情
```

---

## 7. Compose — 渲染与性能 · `cn-fe-rendering-perf`

- **公共 PDP/PLP：** SSR/ISR；拒绝 CSR-only 公共 PDP。  
- LCP 图：首屏 HTML `src`；`fetchpriority="high"`；**从不** `loading="lazy"`。  
- 路由级 code-split：Checkout / 支付 / 猜你喜欢。  
- PLP：先 **服务端分页** 限 DOM；行数仍大再虚拟化（注意 a11y）。  
- 筛选项变更：以 URL 为源，避免顶层巨型 client state 引发整树重绘。  
- 动效：transform/opacity；尊重 `prefers-reduced-motion`。  
- 可见性阶梯：猜你喜欢 = **IO 近视口再 mount**（非 LCP）。

---

## 8. Compose — 错误 / 降级 UX · `cn-fe-error-ux`

| 场景 | 呈现 | 恢复 |
|------|------|------|
| PLP 无结果 | 页级 empty「无匹配商品」+ 清筛选 CTA | 改 query |
| PDP 404 | `not-found` + **HTTP 404** | 回列表 |
| 无库存 | BuyBox 禁用加购 + 文案 | 到货提醒可后置 |
| 加购失败 | inline + 回滚乐观 qty | 重试（幂等 key） |
| 猜你喜欢失败 | 岛内降级/隐藏；**不**炸 Home | 单岛重试 |
| 结算 401 | redirect login + 安全 `from` | 登录回跳 |
| 支付回跳失败 | 订单详情「待支付」+ 再支付 CTA | |
| 刷新失败有缓存 | stale-with-warning | 有界重试 |
| 离线 | 全局非阻塞横幅；写操作禁用或明确失败 | **scoped**；不宣称可离线购物 |

Empty ≠ error ≠ offline ≠ forbidden。骨架几何对齐最终布局（守 CLS）。

---

## 9. Compose — 无障碍 · `cn-fe-a11y`

关键旅程须键盘可完成：

1. 首页进分类/特价 → 打开 PDP → 选规格加购  
2. 购物车 → 结算选地址/时段 → 提交  
3. 「我的」打开订单详情  

要求：原生控件优先；价与库存不只靠颜色；表单错误 `aria-describedby` + 聚焦首错；加购/下单结果 live region；弹层焦点陷阱与归还；虚拟列表用数据 index / 稳定 id，勿用窗口下标当身份。

---

## 10. Compose — Web 安全 · `cn-fe-web-security`

| 面 | MVP |
|----|-----|
| Authz | 订单/地址/车 **服务端强制**；藏按钮 ≠ 授权 |
| Secrets | 无支付密钥进 `NEXT_PUBLIC_*`；仅 public origin |
| XSS | 默认框架转义；`descHtml` 若存在须消毒 + CSP（Report-Only→enforce） |
| Cookie | 会话 `Secure` `HttpOnly` `SameSite` 合适取值 |
| CSRF | cookie 会话 + SameSite 或 CSRF token（跟 BFF 约定） |
| Open redirect | `from` / 支付回跳 allowlist |
| Flags | 灰度 ≠ 权限 |

---

## 11. Compose — 可观测 · `cn-fe-observability`

| 信号 | 用途 |
|------|------|
| RUM CWV by route 模板（`/p/[skuId]` 等） | LCP/INP/CLS 门控 |
| JS error + **私有** source maps + release SHA | 回滚依据 |
| 旅程标记 | view_pdp、add_to_cart、place_order_success/fail |
| 采样 | 高流量采样；错误可更高采样；禁 PII 进标签 |

告警需 owner；与 kill switch 文档互链。

---

## 12. Compose — Feature flags · `cn-fe-feature-flags`

| Flag | 类 | 求值 | 失败默认 |
|------|----|------|----------|
| `ff_guess_you_like` | release | server/BFF bootstrap 或早于 paint | **关**（岛不挂） |
| `ff_new_checkout` | release | server | **旧结算**（fail closed 于新路径） |
| `ff_kill_recs` | ops kill | server | 关推荐 |

每条：owner + remove-by；100% 后删分支。 **不用 flag 做「能不能看别人的订单」。**

---

## 13. Compose — 10× / 缓存边界 · `cn-fe-scaling-evolution`

**当前阶梯停在：** 单应用 + feature 目录 + 路由拆分 +（可选）内部 DS 包。  
**明确不做 day-1：** microfrontends / multi-zones（1 小队无发布队列证据）。

| 层 | 用法 | 失效谁管 |
|----|------|----------|
| 指纹静态资源 | hashed JS/CSS/图 | URL 变即新；`immutable` |
| CDN / ISR HTML | **仅**公共无 Set-Cookie 页 | `s-maxage` / revalidate tag；**个性化页 no-store** |
| App server-state | Query keys | mutation invalidate |
| SW | MVP **不做** | — |

10× 触发：多小队互相堵发布 → 再评估 zones（整段 path）而非 runtime MF 修 LCP。

---

## 14. Stress / Pivot · `cn-frontend-design`

| 故障 | 表现 | 缓解 |
|------|------|------|
| CSR-only PDP 回潮 | 收录空壳 / LCP 崩 | 门禁：首屏 HTML 断言含价图 |
| 个性化进 ISR | 缓存串用户 / SEO 稀释 | 猜你喜欢永不进 `home.shell` |
| 加购乐观无回滚 | 信任破裂 | mutation 失败回滚 + inline |
| 筛选只在 memory | 返回键坏 / 不可分享 | query 为源 |
| 下单非幂等重试 | 双单 | idempotencyKey；UI 防双提交 |
| BFF 变脑 | 价格规则分叉 | BFF 只聚合塑形 |
| MF 提案「优化性能」 | 瀑布/重复依赖 | 用预算+拆包；拒 MF |
| Proxy 当 authz | POST 绕过 | DAL 再鉴权 |

**Pivot 触发**

- 必须多 locale 收录 → URL locale + hreflang（重画 routing SEO）  
- 库存强实时 → 短 stale + 可选推送失效（非默认 WS）  
- 2+ 小队独立发布且路径可切分 → zones；仍先 monorepo 包  
- 完整离线加购 → 显式 SW + 队列（推翻 scoped offline）

---

## 15. Architecture diagram · `cn-fe-architecture-diagram`

主视图：**收录壳 vs 私有交互 + 状态所有权**（非 logo 墙）。

```mermaid
flowchart TB
  subgraph Public["可收录 · SSR/ISR"]
    Home[Home shell]
    PLP[PLP]
    PDP[PDP · title/image/price in HTML]
  end

  subgraph Private["私有 / noindex"]
    Cart[Cart]
    Checkout[Checkout]
    Orders[Orders]
    Guess[GuessYouLike · client island]
  end

  subgraph Client["Client state"]
    Chrome[modals / guest cart ids]
  end

  subgraph Cache["Server state cache"]
    HomeQ["key home.shell"]
    PlpQ["key plp+filters"]
    PdpQ["key pdp+skuId"]
    CartQ["key cart"]
    RecQ["key recs.guess"]
    OrdQ["key orders*"]
  end

  subgraph Edge["ShopApi facade → BFF / domain"]
    API[Edge ops catalog]
  end

  Home --> HomeQ
  Home --> Guess
  Guess --> RecQ
  PLP --> PlpQ
  PDP --> PdpQ
  Cart --> CartQ
  Cart --> Chrome
  Checkout --> CartQ
  Orders --> OrdQ

  HomeQ --> API
  PlpQ --> API
  PdpQ --> API
  CartQ --> API
  RecQ --> API
  OrdQ --> API
```

失败边界：Guess / 次要面板 error boundary 不炸特价主路径；结算错误 inline；公共页保持真实 404。

---

## 16. Trade-offs · `cn-frontend-design`

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Next App Router 单应用 | SEO+SSR 与车结算同仓；适配 1 小队 | 单 deploy 耦合 | 多队发布互相阻塞且路径可分区 → zones |
| 公共壳 SSR/ISR + 个性 client | 收录与 LCP；防个性化索引 | 登录后多一跳推荐 | 「猜你喜欢」变转化关键且可匿名缓存策略 → 再评估边缘片段 |
| 筛选/排序进 URL | 分享、返回、SSR 键稳定 | URL 变长 | 高频键入搜索 → debounce；草稿仍可 local |
| 归一化 sku + page doc | 列表/PDP/推荐共享实体 | key/失效纪律 | 团队搞不定 key → 收敛 document cache 并接受重复 |
| Per-family BFF + RSC join | 首屏 1 RTT；瘦字段 | 多一跳与运维 | 已单资源同形且 RTT 达标 → Direct |
| 登录后车为权威；游客 local ids | 未登录可逛购 | 合并冲突 UX | 游客成交占比极低可强制先登录 |
| 不加微前端 | 避免运行时税与双壳 | 未来多队要再拆 | 有可证发布队列/栈分裂 → 先 zones 后 runtime |
| 分页 PLP（非无限） | SEO/页脚/a11y 更稳 | 少「沉浸刷」 | 运营强要 feed 感 → load-more + 虚拟化，保留可分享页参 |

---

## 17. Weakest point · `cn-frontend-design`

**库存/价格新鲜度与 SEO 缓存张力：** ISR/CDN 公共 HTML 与加购瞬间库存易漂移——用户从收录页看到的价/有货与结算 quote 不一致时，信任事故会早于包体积或列表帧率爆掉；若再误把个性化推荐打进可缓存 Home HTML，会叠加错价与缓存串味。

---

## 18. Skills composed · `cn-frontend-design`

`cn-fe-requirements-scoping` · `cn-fe-ux-budget` · `cn-fe-routing` · `cn-fe-view-composition` · `cn-fe-client-state` · `cn-fe-server-state` · `cn-fe-data-fetching` · `cn-fe-rendering-perf` · `cn-fe-error-ux` · `cn-fe-a11y` · `cn-fe-web-security` · `cn-fe-observability` · `cn-fe-feature-flags` · `cn-fe-scaling-evolution` · `cn-fe-architecture-diagram`
