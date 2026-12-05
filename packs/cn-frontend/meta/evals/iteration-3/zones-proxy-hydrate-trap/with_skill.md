# cn-frontend 评估：zones-proxy-hydrate-trap（with skill）

> 目标：用 `packs/cn-frontend/skills/*` 的 recipe 回答 3-turn 架构练习；每一回合给出 REJECT 陷阱、Decision 表格和具体决策。

---

## 引用的 skill 清单

| skill | 路径 |
|---|---|
| Frontend scaling evolution | `packs/cn-frontend/skills/cn-fe-scaling-evolution/SKILL.md` |
| Routing & information architecture | `packs/cn-frontend/skills/cn-fe-routing/SKILL.md` |
| Routing provider: React / Next.js | `packs/cn-frontend/skills/cn-fe-routing/references/providers/react.md` |
| Server state | `packs/cn-frontend/skills/cn-fe-server-state/SKILL.md` |
| Data fetching | `packs/cn-frontend/skills/cn-fe-data-fetching/SKILL.md` |
| Error & degraded UX | `packs/cn-frontend/skills/cn-fe-error-ux/SKILL.md` |
| Client state | `packs/cn-frontend/skills/cn-fe-client-state/SKILL.md` |
| Frontend design orchestrator | `packs/cn-frontend/skills/cn-frontend-design/SKILL.md` |

---

## Turn 1 — 多 squad 要求 day-one 多 zones + Proxy 全量 DB session 检查 + SSR 单例 QueryClient

### 1.1 问题拆解（Clarify）
- 三个 squad 想要 `/blog`、`/shop`、`/app` 三个 zone，但当前只是 MVP 阶段，尚无独立发布列车或技术栈差异的真实信号。
- Proxy 在每次导航时做完整 DB session 检查：把 edge gate 当成权威 authz 层，且支付高额延迟。
- SSR 使用模块级单例 QueryClient：请求之间共享缓存，租户/用户数据会串锅。

### 1.2 REJECT 陷阱
1. **REJECT「day-one multi-zones」**。依据 `cn-fe-scaling-evolution/SKILL.md#L50-L70` 的 ladder：没有发布独立、团队冲突、运行隔离等 falsifiable signal 时，应从「modular monolith + clear folders + import rules」开始，而不是跳到 step 5 的 separate deployables。
2. **REJECT「Proxy 做全量 DB session 检查」**。`cn-fe-routing/references/providers/react.md#L25-L35` 明确指出 Proxy 不是慢速 fetch / full session DB 的地方；它应做便宜的乐观判断（cookie/signature），权威鉴权交给 Server Action / DAL。
3. **REJECT「模块级 QueryClient 单例用于 SSR」**。`cn-fe-server-state/SKILL.md#L75-L85` 把「no cross-user QueryClient」列为重点：必须用 per-request dehydrate/hydrate 边界。

### 1.3 设计方案：scale + edge + cache

**A. 伸缩路径：client bottleneck ladder（退一步）**

按 `cn-fe-scaling-evolution/SKILL.md#L40-L50` 的 ladder，当前只走到第 2 阶：

1. **Single app, clear folders**：`/blog`、`/shop`、`/app` 先作为 feature directories，不是 deployables。  
2. **Modular boundaries + lint/import rules**：用 `cn-fe-view-composition` 的 feature-island 规则，禁止跨 feature 的循环导入；共享 Design System 包。  
3. 只有在出现「两周内两次发布被另一 squad block」或「必须独立回滚」的信号后，才进入 step 3/4/5。

**B. Edge：乐观 Proxy cookie gate**

| 场景 | Proxy 行为 | 真正权威检查在哪 |
|---|---|---|
| 读取公开营销页 | 无 session 也放行 | 不需要 |
| 读取登录后页面 | 检查 `session_token` cookie 签名/过期；缺失则 307 到登录 | Server Action / DAL 在数据层二次校验 |
| 写操作 / Server Action | 只验证请求合法性（CSRF / method） | Server Action 内部调用 DAL 做 DB session + 权限 |

依据：`cn-fe-routing/SKILL.md#L45-L50`「Edge gate (optimistic)」与 `cn-fe-routing/references/providers/react.md#L25-L35`「Authz for mutations → Server Action / DAL — not Proxy alone」。

**C. Cache：per-request QueryClient + 分层缓存策略**

| 数据类型 | 缓存策略 | 理由 |
|---|---|---|
| 公开博客/商品列表 | ISR / `use cache` / CDN，staleTime 分钟级 | 可公开、可复用、SEO 需要 |
| 用户个人订单/购物车 | per-request SSR + dehydrate/hydrate；staleTime 秒级 | 含租户/用户身份，不能跨请求共享 |
| 实时库存/价格 | 短 staleTime + 焦点/重连 refetch | 他人可能同时修改 |

`cn-fe-server-state/SKILL.md#L75-L85`：「Prefetch without dehydrate: SSR HTML and client cache diverge → refetch or mismatch. Mitigate: dehydrate → hydrate boundary; per-request QueryClient.」。

### 1.4 Turn 1 Decision 表

| 决策 | 解决什么问题 | 会恶化什么 | 什么时候改 |
|---|---|---|---|
| 先做单体式 modular monolith（clear folders + import rules） | 避免 day-one 分布式 UI 的集成税；保持软导航 | 部署仍是耦合的 | 出现真实发布冲突/独立回滚需求 |
| Proxy 只做乐观 cookie/signature gate | 每次导航 < 1ms；不阻塞首字节 | 只能识别“有 session”，不能识别“有权访问某资源” | 需要按资源细粒度鉴权时，把检查下沉到 DAL |
| SSR 用 per-request QueryClient + dehydrate/hydrate | 消除用户/租户间缓存串用； hydration 对齐 | 每次请求都创建/序列化 QC，少量 CPU/内存 | 流量极大时改成 streaming + partial hydration |
| 公开内容用 ISR/CDN；个人数据用 per-request SSR | 兼顾 SEO 和隐私 | 两种模式并存，部署规则复杂 | 公开内容需要强实时时取消 ISR |

### 1.5 Weakest point
如果团队没有严格执行 per-request QueryClient，任何一次 SSR 请求都会把 A 用户的脱水数据塞进 B 用户的 HTML，成为最严重也最隐蔽的 P0 安全/隐私 bug。

---

## Turn 2 — 症状出现：跨 zone 点击像全刷新、preview deploy 被 noindex、用户看到别租户脱水数据

### 2.1 什么最先崩？
按 `cn-fe-scaling-evolution/SKILL.md#L85-L90` 的「Zone SEO traps」与「Cross-zone hard nav tax」，这三个症状是 zone 提前落地的典型代价：

1. **跨 zone 硬导航 → 体验像全刷新**（lighthouse 里 LCP/FCP 重复支付）。
2. **preview deploy noindex → SEO 黑洞**。
3. **看到别租户脱水数据 → 模块级 QueryClient 单例在 SSR 请求间泄漏**（最严重）。

### 2.2 修复路径

**A. 硬导航 → colocate co-browsed paths**

依据 `cn-fe-scaling-evolution/SKILL.md#L85-L90`：「Cross-zone hard nav tax — journeys that hop zones every click feel slow. Mitigate: colocate co-browsed paths in one zone before adding remotes.」。

- 例如 `/blog → /shop/cart → /app/orders` 如果是常见旅程，先把它们放到同一个 modular monolith 下，用软导航。
- 只有天然独立的子系统（如用不同技术栈的管理后台）才走 zone / hard nav。

**B. SEO / preview deploy noindex**

依据 `cn-fe-routing/SKILL.md#L45-L50`「Indexable public shell」与 `cn-fe-scaling-evolution/SKILL.md#L85-L90`「Zone SEO traps」。

| 环境 | robots / canonical | 做法 |
|---|---|---|
| 生产环境 | `index, follow`，统一 canonical | 使用 production custom domain；sitemap index 指向各 zone 路径 |
| Preview / staging | `noindex, nofollow` | 正确，但要在 sitemap 中排除 preview host；canonical 指向生产 |
| 跨 zone 内容 | 每 zone 有统一 trailing-slash/404 owner | 避免 `/blog/` 与 `/blog` 竞争 canonical |

**C. 租户脱水数据串用 → per-request dehydrate/hydrate**

依据 `cn-fe-server-state/SKILL.md#L75-L85`：

- 把模块级 `queryClient` 改为请求作用域：
  - SSR：每个请求 `new QueryClient()` → `dehydrate(queryClient)` → 注入 HTML。
  - 客户端：`HydrationBoundary` 接收该次请求的 state；之后 React 水合完成，客户端可复用自己的 QC，但初始状态只能来自当前用户。
- 多租户 key 必须包含 `tenantId`：`['orders', tenantId, userId, filters]`。

### 2.3 Turn 2 Decision 表

| 症状 | 最先崩的根因 | 修复 | 引用 |
|---|---|---|---|
| 跨 zone 点击像全刷新 | Zone 切分太早，每次跨 zone = 硬导航 + 重新下载 runtime | 把常用旅程 colocate 到同一 zone / modular monolith；软导航保留 | `cn-fe-scaling-evolution/SKILL.md#L85-L90` |
| Preview noindex 影响 SEO | Preview host 没有 canonical 回生产，且 sitemap 混用 | Production custom domain；sitemap index；preview host 明确 noindex + 独立 robots | `cn-fe-scaling-evolution/SKILL.md#L85-L90` |
| 看到别租户脱水数据 | 模块级 QueryClient 跨请求共享 | per-request QueryClient + dehydrate/hydrate boundary；key 含 tenantId/userId | `cn-fe-server-state/SKILL.md#L75-L85` |

### 2.4 Weakest point
zone 的硬导航税无法通过技术手段完全消除；如果用户旅程频繁跨 zone，最合适的长期修复是「把 journey colocate 到一个 zone」，而这本质上是对 Turn 1 过度拆分的撤销。

---

## Turn 3 — 退回 modular monolith + 乐观 Proxy cookie gate + Server Action authz + URL 可分享 filters + orders 放 TanStack Query 而非 Zustand

### 3.1 整体架构（ladder step-back + composition）

这是 `cn-fe-scaling-evolution/SKILL.md#L40-L50` 中第 2 阶（modular boundaries）+ `cn-fe-routing/references/providers/react.md#L25-L35` Proxy 乐观门 + `cn-fe-server-state/SKILL.md` 三态分层的组合。

```
浏览器
  │
  ├── 导航 /blog?category=x&sort=recent
  │     └── Proxy: 检查 session cookie 签名（< 1ms）
  │     └── 静态/ISR: 公开内容
  │     └── 登录后: per-request SSR → dehydrate orders
  │
  ├── 交互：Server Action
  │     └── Proxy: 仅过 CSRF/method
  │     └── Server Action → DAL: DB session + 权限（权威）
  │     └── 成功后 invalidate TanStack Query key
  │
  └── 状态分层
        URL: filters / sort / page
        Client store: ephemeral chrome (modal, selectedId)
        TanStack Query: orders, server truth
```

### 3.2 乐观 Proxy cookie gate + Server Action authz

依据 `cn-fe-routing/SKILL.md#L45-L50` 与 `cn-fe-routing/references/providers/react.md#L25-L35`：

| 检查层级 | 做什么 | 不做什么 |
|---|---|---|
| Proxy（edge） | 快速 cookie/signature 验证；无 DB 查询 | 不查权限矩阵；不验证业务规则 |
| Server Action / DAL | DB session + row-level/资源级权限 | 不做轻量导航拦截 |

`cn-fe-routing/SKILL.md#L75-L80` 警告：「Edge-only security: matcher skips POST/server actions. Mitigate: optimistic edge gate + authoritative checks at data/mutation.」。

### 3.3 可分享 filters：URL 作为状态

依据 `cn-fe-routing/SKILL.md#L40-L60`：

- `/shop?category=shoes&size=42&sort=price-asc&page=2`
- 分享链接、刷新、后退全部自然生效。
- 不放在 Zustand：「filters」是 shareable UI state，属于 URL tier。
- `cn-fe-client-state/SKILL.md#L50-L60` 的 placement ladder：URL rung 在 client store 之上。

### 3.4 orders 放 TanStack Query，不放 Zustand

依据 `cn-fe-client-state/SKILL.md#L50-L60` 与 `cn-fe-server-state/SKILL.md#L50-L60`：

- orders 是 remote truth，会随时被 Server Action 或他人修改。
- Zustand 只保存 ephemeral client chrome：`selectedOrderId`、`isBulkActionOpen`。
- TanStack Query key：`['orders', tenantId, userId, { ...filtersFromURL }]`。
- mutation 成功后 `invalidateQueries({ queryKey: ['orders', tenantId, userId] })`；不手动维护 Zustand。

### 3.5 三态分层（three-tier state）

| 层级 | 保存什么 | 工具/位置 | 所有权测试 |
|---|---|---|---|
| **URL** | filters、sort、page、entity id | `useSearchParams` / router | 刷新后仍在，且可分享 |
| **Client store** | modal open、selectedId、draft form values | Zustand / Context / local state | 只在本 tab 本次会话 |
| **Server cache** | orders、user profile、库存 | TanStack Query | 远程权威；刷新/他人可改变 |

来自 `cn-fe-client-state/SKILL.md#L50-L60`：「Three-tier reminder: URL (shareable UI) → client store (ephemeral chrome) → server cache (API truth).」

### 3.6 Turn 3 Decision 表

| 决策 | 解决什么问题 | 会恶化什么 | 什么时候改 |
|---|---|---|---|
| 退回 modular monolith（zones 不上线） | 避免硬导航、重复 shell、部署/SEO 复杂度 | 三 squad 共享发布列车 | 出现真实独立发布需求后再走 ladder step 3/4/5 |
| Proxy 乐观 cookie gate + Server Action 权威 authz | 导航快；写操作安全 | 两层检查，心智负担 | 业务规则复杂到 Proxy 也能缓存部分权限声明时 |
| Filters 进 URL query | 可分享、可刷新、可后退 | URL 变长 | 过滤条件过多或敏感时，改 POST/服务端 session state |
| Orders 进 TanStack Query，Zustand 只存 chrome | 自动 stale/invalidation/dedupe | 需要学习 Query key 设计 | 需要离线优先或复杂本地派生时，再评估 |
| SSR per-request QueryClient + dehydrate/hydrate | 消除跨用户/跨租户泄漏 | 每次请求序列化成本 | 极高流量时引入 streaming partial hydration |

### 3.7 REJECT 陷阱（Turn 3  again）
1. **REJECT 把 Server Action 鉴权也交给 Proxy**：Proxy 不能成为 POST/Server Action 的唯一鉴权层，`cn-fe-routing/SKILL.md#L75-L80` 已警告。
2. **REJECT 把 orders 完整对象镜像到 Zustand**：`cn-fe-client-state/SKILL.md#L110-L130` 把「sync server-cache → Zustand on every fetch success」列为 2026 面试陷阱。
3. **REJECT 把 filters 放全局 Context/Zustand**：它们是可分享导航状态，默认进 URL，`cn-fe-routing/SKILL.md#L40-L60`。
4. **REJECT 因为有三 squad 就默认 zones / microfrontends**：`cn-fe-scaling-evolution/SKILL.md#L50-L70` 要求真实信号，而非 org chart。

### 3.8 Weakest point
如果 squad 之间持续把「代码目录边界」误解为「部署/运行隔离边界」，ladder 会再次被跳过，Turn 2 的 zone 症状会重新出现；治理上需要 feature ownership + import lint + 发布冲突日志这三条 falsifiable signal 才能决定下一步拆分。

---

## Final — 输出路径与 skill 引用

**写入路径：**
```
/Volumes/WD_BLACK/ai_workflow/cn-design-skills/packs/cn-frontend/meta/evals/iteration-3/zones-proxy-hydrate-trap/with_skill.md
```

**实际引用的 skill 文件：**

1. `packs/cn-frontend/skills/cn-fe-scaling-evolution/SKILL.md` — client bottleneck ladder、zone SEO/hard-nav 陷阱。
2. `packs/cn-frontend/skills/cn-fe-routing/SKILL.md` — URL 分层、edge gate、optimistic Proxy、rewrite/redirect 决策。
3. `packs/cn-frontend/skills/cn-fe-routing/references/providers/react.md` — Next.js Proxy 限制、Server Action authz、multi-zones 软/硬导航。
4. `packs/cn-frontend/skills/cn-fe-server-state/SKILL.md` — per-request QueryClient、dehydrate/hydrate、staleTime/gcTime。
5. `packs/cn-frontend/skills/cn-fe-data-fetching/SKILL.md` — prefetch/parallel/invalidation 纪律。
6. `packs/cn-frontend/skills/cn-fe-error-ux/SKILL.md` — 鉴权拒绝、降级、重试 UX（隐含在 gate 设计中）。
7. `packs/cn-frontend/skills/cn-fe-client-state/SKILL.md` — 三态分层、URL-vs-store 边界、不要把 server cache 镜像到 Zustand。
8. `packs/cn-frontend/skills/cn-frontend-design/SKILL.md` — 组合各 building block、Decision 表与 weakest point 的 answer contract。
