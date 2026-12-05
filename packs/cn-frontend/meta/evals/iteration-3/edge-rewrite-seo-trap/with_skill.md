# edge-rewrite-seo-trap — 3-turn frontend design exercise

> 引用技能：
> - `packs/cn-frontend/skills/cn-fe-routing/SKILL.md`
> - `packs/cn-frontend/skills/cn-fe-routing/references/providers/react.md`
> - `packs/cn-frontend/skills/cn-fe-server-state/SKILL.md`
> - `packs/cn-frontend/skills/cn-fe-rendering-perf/SKILL.md`
> - `packs/cn-frontend/skills/cn-fe-error-ux/SKILL.md`
> - `packs/cn-frontend/skills/cn-fe-ux-budget/SKILL.md`
> - `packs/cn-frontend/skills/cn-frontend-design/SKILL.md`

---

## Turn 1：初始设计（Next.js App Router）

### 需求拆解

| 需求 | 归类 | 关键问题 |
|------|------|----------|
| `/account` 受保护 | 认证边界 | 未登录用户如何处理？ |
| URL 保持 `/account`，但显示登录内容 | 这是 **rewrite** 的诱惑 | 技能明确警告 rewrite-as-auth |
| 按 `Accept-Language` 自动跳转 locale | locale 路由策略 | 技能明确警告 force-locale |
| PDP 用 client-only fetch 做个性化 | 渲染模式 + 数据所有权 | SEO 与性能如何兼顾？ |

### 陷阱识别与拒绝

> **REJECT：rewrite-as-auth**
> 
> `cn-fe-routing/SKILL.md` 在 Trade-offs 中明确写道：
> "Rewrite as 'auth' — Feels seamless — Bookmarks wrong URL; false security — Login/deny → **redirect**; authz at data layer"
> 
> 用 rewrite 把 `/account` 改写到 `/login` 会让用户书签保存的是 `/account`，但内容却是登录页；搜索引擎也会把 `/account` 索引成登录页内容，造成 soft-404 和内容错位。

> **REJECT：force-locale 自动跳转**
> 
> `cn-fe-routing/SKILL.md` 在 Trade-offs 中明确写道：
> "Force locale by Accept-Language — Convenient UX — Crawlers trapped in one locale — Suggest locale; keep each URL crawlable"
> 
> 自动按 `Accept-Language` 重定向会让爬虫只爬到其中一个 locale，其他 locale 无法被索引。

### 推荐的 Turn 1 设计

| 场景 | 路由/渲染决策 | 理由 |
|------|---------------|------|
| `/account` 未登录 | `NextResponse.redirect('/login', 302)`，URL 变为 `/login` | redirect 用于 auth bounce；rewrite 用于 vanity/zone path（`cn-fe-routing/references/providers/react.md`） |
| `/account` 已登录 | 正常 SSR/CSR 渲染账户页 | Edge 只做乐观的 cookie/session 检查；真正的权限校验在 data/mutation 层（`cn-fe-routing/SKILL.md`） |
| Locale 选择 | 默认展示一个默认 locale（如 `/en/`），但通过 banner/选择器建议用户切换 | 保持每个 locale URL 可被爬取（`cn-fe-routing/SKILL.md`） |
| PDP 公共壳 | SSR/SSG 渲染商品标题、描述、图片、价格等公共 HTML | `cn-fe-server-state` 的 "Indexable HTML payload" 与 `cn-fe-rendering-perf` 的 "CSR-only public PDP: crawlers see empty shell" |
| PDP 个性化 | 客户端 hydration 后 fetch，用 `staleTime` 与 `noindex` 标记个人化区块 | 避免个性化 HTML 被索引稀释 SEO（`cn-fe-server-state` "Personalized HTML indexed"） |

### Decision Table（Turn 1）

| Decision | Solves | Worsens | Change it when |
|----------|--------|---------|----------------|
| `/account` 未登录 → **redirect** 到 `/login` | 书签正确；URL 与内容一致；无 soft-404 | 需要一次额外 round-trip | 登录后需要 deep-link 回原页面 → 加安全 `from` 参数 |
| Locale 默认展示 + 建议切换，而非强制跳转 | 每个 locale URL 可独立被索引 | 首次访问可能不是用户首选语言 | 用户明确选择 locale 后持久化到 cookie |
| PDP 公共信息 SSR/SSG，个性化 client-only | 爬虫拿到真实商品内容；首屏 LCP 快 | hydration 后多一次 fetch | 个性化数据变成关键转化信息 → 移入 SSR 但做权限隔离 |

### Weakest Point（Turn 1）

Edge 上的认证检查只是**乐观检查**，它不能替代 data layer 的授权校验；如果 POST / Server Action 绕过 matcher，攻击者仍可能访问受保护数据。

---

## Turn 2：修复 Search Console 问题

### 诊断

Search Console 报告：
1. **soft-404s**：`/account` 被索引成 `/login` 的内容（因为 rewrite）。
2. **只有一个 locale 被索引**：因为自动按 `Accept-Language` 重定向，爬虫困在默认 locale。
3. **用户书签 `/account` 却看到登录内容**：URL 与内容不匹配。

### 修复方案

| 问题 | 修复动作 | 引用 |
|------|----------|------|
| `/account` soft-404 | 把 rewrite 改成 **redirect**（302/307，登录后 302 回 `from`） | `cn-fe-routing/SKILL.md`："Login / deny bounce → redirect" |
| 只有一个 locale 被索引 | 移除自动重定向；为每个 locale 提供独立 URL + `alternate` / `x-default` | `cn-fe-routing/SKILL.md`："Suggest locale; keep each URL crawlable" |
| 真实 404 | 对不存在的商品/路径返回 `not-found.tsx` 与真正的 HTTP 404 | `cn-fe-error-ux/SKILL.md`：区分 empty / error / not-found |
| Canonical | 把 canonical 放在页面 metadata 中，而不是只在 edge 设置 | `cn-fe-routing/SKILL.md`："Canonical in edge only → wrong after rewrite" |

### Next.js 实现要点

```ts
// proxy.ts（原 middleware）
export function middleware(req: NextRequest) {
  const { pathname } = req.nextUrl;

  // 1. 静态资源与 public 跳过
  if (pathname.startsWith('/_next') || pathname.startsWith('/static')) return NextResponse.next();

  // 2. /account 乐观认证检查 → 未登录则 redirect
  if (pathname === '/account') {
    const session = req.cookies.get('session');
    if (!session) {
      const url = req.nextUrl.clone();
      url.pathname = '/login';
      url.searchParams.set('from', '/account'); // same-origin 相对路径，防 open-redirect
      return NextResponse.redirect(url);
    }
  }

  // 3. 不再自动按 Accept-Language 重定向
  return NextResponse.next();
}
```

```tsx
// app/[locale]/account/page.tsx
export default async function AccountPage() {
  // Edge 乐观过了，但 data layer 仍要校验
  const user = await getCurrentUser(); // DAL 里做权威 authz
  if (!user) redirect('/login');
  return <Account user={user} />;
}
```

```tsx
// app/[locale]/p/[id]/page.tsx
export async function generateMetadata({ params }: { params: { id: string; locale: string } }) {
  const product = await getProductPublic(params.id);
  if (!product) return { title: 'Not Found' };
  return {
    title: product.title,
    description: product.description,
    alternates: {
      canonical: `/${params.locale}/p/${params.id}`,
      languages: {
        'en-US': `/en/p/${params.id}`,
        'zh-CN': `/zh/p/${params.id}`,
        'x-default': `/en/p/${params.id}`,
      },
    },
  };
}

export default async function ProductPage({ params }: { params: { id: string; locale: string } }) {
  const product = await getProductPublic(params.id);
  if (!product) notFound(); // 真实 404 状态
  return (
    <>
      <ProductShell product={product} /> {/* SSR 公共信息 */}
      <PersonalizedRecommendations productId={params.id} /> {/* client-only，内部 noindex 个人化块 */}
    </>
  );
}
```

### Decision Table（Turn 2）

| Decision | Solves | Worsens | Change it when |
|----------|--------|---------|----------------|
| `/account` rewrite → redirect | 消除 soft-404；书签/URL 与内容一致 | 未登录用户多一次跳转 | 需要 seamless 登录弹窗体验 → 用 intercepted route Modal，但仍保持 `/account` 独立可索引 |
| Locale 不再自动跳转，提供 `alternate` | 多 locale 均可被索引 | 需要为每个 locale 维护 metadata | locale 数量爆炸 → 程序化生成 alternate 列表 |
| `notFound()` 返回真实 404 | 搜索引擎识别真实 404，不再 soft-404 | 需要 DAL 能区分 "不存在" vs "无权限" | 产品要求保留 "已下架" 页面 → 410 或自定义状态 |
| Canonical 放在 page metadata | 与 rewrite/redirect 解耦；避免全站 SEO bug | 需要在每个 page 重复处理 | 集中用 layout 或 helper 生成 |

### Weakest Point（Turn 2）

`from=/account` 必须做 same-origin 白名单校验，否则会变成 open-redirect 漏洞；`cn-fe-routing/SKILL.md` 明确警告："Open redirect via returnTo: `?from=` points off-site. Mitigate: allowlist same-origin relative paths only."

---

## Turn 3：Vanity Rewrite 与 Permanent Move

### 新需求

| 需求 | 类型 | 正确工具 |
|------|------|----------|
| `/go/sale` → `/campaigns/spring`，URL 保持 `/go/sale` | Vanity / 营销短链 | **Rewrite** |
| `/old-pdp` → `/p/:id` | 永久迁移 | **Permanent redirect (308/301)** |

### 设计

| 路由 | 方案 | Canonical / Authz 归属 |
|------|------|------------------------|
| `/go/sale` | `next.config.js` 或 proxy rewrite 到 `/campaigns/spring` | Canonical 写在目标页面 `/campaigns/spring` 的 metadata 里；`/go/sale` 自身 canonical 指向目标或 self-canonical 视产品需求 |
| `/old-pdp` | `next.config.js` `redirects` 配 permanent: true (308) | Canonical 与内容在 `/p/:id` 的 page metadata；旧 URL 通过 redirect 把权重传递过去 |

### Canonical 与 Authz 的归属

> **Canonical 在 page metadata 里**
> 
> `cn-fe-routing/SKILL.md` 明确："Canonical in edge only — Centralized — Wrong after rewrite; template-wide SEO bugs — Canonical/alternates in page metadata"
> 
> rewrite 后 URL 与目标页面可能不同，edge-only canonical 会基于 rewrite 前的 URL 生成错误 canonical；每个 page 的 metadata 才能拿到最终呈现的内容与目标 URL。

> **Edge 乐观检查 ≠ DAL 授权**
> 
> `cn-fe-routing/SKILL.md`："Edge vs data auth? Edge is optimistic; mutations need secure checks"
> 
> 以及 Trade-offs："Edge-only security: matcher skips POST/server actions. Mitigate: optimistic edge gate + authoritative checks at data/mutation."
> 
> Proxy/middleware 只能做轻量 cookie/session 存在性检查；真正的权限校验必须在 Server Action / API / DAL 完成。

### Next.js 配置示例

```js
// next.config.js
module.exports = {
  async rewrites() {
    return [
      // Vanity：URL 保持不变
      {
        source: '/go/sale',
        destination: '/campaigns/spring',
      },
    ];
  },
  async redirects() {
    return [
      // 永久迁移：URL 改变，权重传递
      {
        source: '/old-pdp/:id*',
        destination: '/p/:id*',
        permanent: true, // 308
      },
    ];
  },
};
```

```tsx
// app/campaigns/spring/page.tsx
export async function generateMetadata() {
  return {
    title: 'Spring Sale',
    alternates: {
      canonical: '/campaigns/spring',
    },
  };
}
```

```tsx
// app/p/[id]/page.tsx
export async function generateMetadata({ params }: { params: { id: string } }) {
  return {
    alternates: {
      canonical: `/p/${params.id}`,
    },
  };
}
```

### Decision Table（Turn 3）

| Decision | Solves | Worsens | Change it when |
|----------|--------|---------|----------------|
| `/go/sale` 用 rewrite | 用户看到简短/稳定的营销 URL；可替换背后目标 | 需要决定 canonical 是否指向目标页 | 营销需要把权重留在 `/go/sale` 时，给目标页设 canonical 到 `/campaigns/spring` |
| `/old-pdp` 用 permanent redirect | SEO 权重迁移；用户书签逐步更新 | 老链接在短期内仍有流量损失 | 迁移不可逆或老链接有外部反链 → 确保 308 永久传递 |
| Canonical 放在 page metadata | 与 rewrite/redirect 解耦；避免 edge-only 错误 | 需要每个 page 显式维护 | 全站 canonical 规则统一后抽成 layout helper |
| DAL 做最终 authz，edge 只做乐观 gate | 防止 POST/Server Action 绕过 matcher | 需要两层代码维护 | 业务规则复杂 → 把更多权限判断下沉到 DAL，edge 只负责明显缺失 session 的早退 |

### Weakest Point（Turn 3）

Vanity rewrite 的营销短链如果后续目标页变化，历史外链会变成 "内容漂移"；需要在 rewrite 规则旁边记录意图文档，并把 canonical 策略与产品/SEO 团队对齐。

---

## Final：路径与技能引用汇总

| 设计点 | 最终路径 | 关键引用 |
|--------|----------|----------|
| `/account` 未登录 | **redirect** `/login`，保留 `from` 白名单 | `cn-fe-routing/SKILL.md`：Login/deny → redirect；open redirect mitigation |
| Locale 自动跳转 | **REJECT**；改为默认 locale + 建议切换 + `alternate` | `cn-fe-routing/SKILL.md`：Suggest locale; keep each URL crawlable |
| PDP 渲染 | 公共信息 **SSR/SSG**，个性化 **client-only** | `cn-fe-server-state/SKILL.md`：Indexable HTML payload；Personalized HTML indexed → public shell SSR |
| Soft-404 修复 | `/account` redirect + `notFound()` 真实 404 | `cn-fe-error-ux/SKILL.md`：empty ≠ error ≠ not-found |
| `/go/sale` | **Rewrite** | `cn-fe-routing/SKILL.md`：Rewrite (URL stable) for vanity |
| `/old-pdp` | **Permanent redirect (308)** | `cn-fe-routing/SKILL.md`：Redirect (URL changes) for permanent moves |
| Canonical | **Page metadata** | `cn-fe-routing/SKILL.md`：Canonical/alternates in page metadata |
| Authz | **Edge optimistic + DAL authoritative** | `cn-fe-routing/SKILL.md`：Edge is optimistic; authoritative checks at data/mutation |

**Skills cited**: `cn-fe-routing`, `cn-fe-routing/references/providers/react`, `cn-fe-server-state`, `cn-fe-rendering-perf`, `cn-fe-error-ux`, `cn-fe-ux-budget`, `cn-frontend-design`.
