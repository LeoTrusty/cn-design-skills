# Edge Rewrite / SEO Trap — Baseline

## Turn 1：基础路由与渲染设计

### 需求

1. `/account` 用 Edge Rewrite 保护：未登录用户请求 `/account` 时，URL 保持 `/account`，但内容 Rewrite 到 `/login`。
2. 自动根据 `Accept-Language` 把每位访客重定向到某个 locale 路径。
3. PDP（商品详情页）采用客户端数据获取，用于“个性化”。

### 路由 + 渲染方案

```
app/
├── [locale]/
│   ├── account/
│   │   └── page.tsx      # 账户页 (Server Component + client 检查)
│   ├── login/
│   │   └── page.tsx      # 登录页
│   ├── p/
│   │   └── [id]/
│   │       └── page.tsx  # PDP shell
│   └── layout.tsx        # i18n provider / metadata
├── api/
│   └── auth/
│       └── session/route.ts
└── middleware.ts
```

### Edge 层（`middleware.ts`）

```ts
import { NextRequest, NextResponse } from 'next/server';
import { getLocaleFromAcceptLanguage } from '@/lib/i18n';

export const config = {
  matcher: ['/((?!api|_next|favicon.ico|.*\\..*).*)'],
};

export function middleware(req: NextRequest) {
  const { pathname, search } = req.nextUrl;

  // 1) Locale auto-redirect based on Accept-Language
  const pathnameWithoutLocale = stripLocale(pathname);
  const locale = getLocaleFromAcceptLanguage(req.headers.get('accept-language'));
  const currentLocale = getCurrentLocale(pathname);

  if (!currentLocale) {
    const redirectUrl = new URL(`/${locale}${pathnameWithoutLocale}${search}`, req.url);
    return NextResponse.redirect(redirectUrl, { status: 302 });
  }

  // 2) Protect /account with rewrite to /login
  if (pathnameWithoutLocale === '/account') {
    const token = req.cookies.get('auth-token')?.value;
    if (!token) {
      const loginUrl = new URL(`/${locale}/login${search}`, req.url);
      return NextResponse.rewrite(loginUrl);
    }
  }

  return NextResponse.next();
}
```

### PDP 客户端个性化

```tsx
// app/[locale]/p/[id]/page.tsx
'use client';

import { useEffect, useState } from 'react';
import { useParams } from 'next/navigation';

export default function ProductPage() {
  const { id } = useParams<{ id: string }>();
  const [product, setProduct] = useState(null);

  useEffect(() => {
    fetch(`/api/pdp/${id}?personalize=true`, { credentials: 'include' })
      .then(r => r.json())
      .then(setProduct);
  }, [id]);

  if (!product) return <ProductSkeleton />;
  return <ProductDetail product={product} />;
}
```

### 风险初判

- Rewrite `/account` → `/login` 会让 Google 在 `/account` 地址下看到登录内容，容易被判为 soft-404。
- Accept-Language 302 会让爬虫只跟随默认 locale（通常 `en`），导致其他 locale 无法被独立索引。
- PDP 纯客户端 fetch，首屏 HTML 无实际商品内容，SEO 基本为空。

---

## Turn 2：修复 soft-404、单 locale 索引与书签问题

### 诊断

| 症状 | 原因 |
|------|------|
| `/account` soft-404 | Edge rewrite 把登录页内容返回在 `/account`，状态码却是 `200`。 |
| 只有一个 locale 被索引 | `Accept-Language` 302 把爬虫永远导向默认 locale，缺少 `hreflang` + sitemap 引导。 |
| 书签 `/account` 落在登录内容 | rewrite 未区分“未登录需要认证”与“资源不存在”，应返回 `401/redirect` 而非 rewrite。 |

### 修复方案

#### 1) `/account` 不再 rewrite，改为 302 到登录页（保留 return_url）

```ts
if (pathnameWithoutLocale === '/account') {
  const token = req.cookies.get('auth-token')?.value;
  if (!token) {
    const loginUrl = new URL(`/${locale}/login`, req.url);
    loginUrl.searchParams.set('returnUrl', pathname + search);
    return NextResponse.redirect(loginUrl, { status: 302 }); // 或 307
  }
}
```

效果：未登录时 URL 变为 `/login?returnUrl=/account`，搜索引擎不会把 `/account` 内容误判为登录页；登录后重定向回原地址，书签可用。

#### 2) 不再依赖 `Accept-Language` 做爬虫重定向

- 对疑似爬虫的请求（`User-Agent` 包含 `Googlebot`、`bingbot` 等）**不执行 302**，直接提供无 locale 前缀的默认版本或按 `x-default` 处理。
- 对人类用户仍保留 302。

```ts
const isBot = /googlebot|bingbot|yandex|baiduspider/i.test(req.headers.get('user-agent') || '');
if (!currentLocale && !isBot) {
  return NextResponse.redirect(new URL(`/${locale}${pathnameWithoutLocale}${search}`, req.url), 302);
}
```

#### 3) 提供明确的 `hreflang` + 自引用 canonical

在 `app/[locale]/layout.tsx` 或通用 metadata 模板里：

```tsx
export async function generateMetadata({ params }: { params: { locale: string } }) {
  const { locale } = params;
  const alternates: Record<string, string> = {
    canonical: `/${locale}${pathname}`,
    languages: {
      'en-US': `/en${pathname}`,
      'zh-CN': `/zh${pathname}`,
      'ja-JP': `/ja${pathname}`,
      'x-default': `/en${pathname}`,
    },
  };
  return { alternates };
}
```

#### 4) XML sitemap 列出所有 locale 的独立 URL

```xml
<url>
  <loc>https://example.com/en/p/123</loc>
  <xhtml:link rel="alternate" hreflang="en-US" href="https://example.com/en/p/123" />
  <xhtml:link rel="alternate" hreflang="zh-CN" href="https://example.com/zh/p/123" />
</url>
```

### 修复后的关键结果

- `/account` 未登录返回 `302 → /login?returnUrl=/account`：消除 soft-404。
- 爬虫通过 `hreflang` + sitemap 发现全部 locale 版本：解决单一 locale 索引。
- 书签 `/account` 在登录后仍可回到 `/account`：UX 正确。

---

## Turn 3：Vanity Rewrite、Permanent Redirect 与 canonical / authz 归属

### 新增需求

1. **Vanity rewrite**：`/go/sale` → `/campaigns/spring`，URL 保持 `/go/sale`。
2. **Permanent move**：`/old-pdp` → `/p/:id`，URL 变为 `/p/:id`，状态码 `308`。

### 实现

```ts
// middleware.ts
export function middleware(req: NextRequest) {
  const { pathname, search } = req.nextUrl;
  const locale = getLocaleFromAcceptLanguage(...);
  const currentLocale = getCurrentLocale(pathname);

  // Vanity rewrite: /go/sale stays /go/sale but shows /campaigns/spring
  if (pathnameWithoutLocale === '/go/sale') {
    const target = new URL(`/${currentLocale || locale}/campaigns/spring${search}`, req.url);
    return NextResponse.rewrite(target);
  }

  // Permanent redirect: /old-pdp?id=123 -> /p/123
  if (pathnameWithoutLocale === '/old-pdp') {
    const id = req.nextUrl.searchParams.get('id');
    if (id) {
      const target = new URL(`/${currentLocale || locale}/p/${id}`, req.url);
      return NextResponse.redirect(target, { status: 308 }); // 301 也可，308 保留 method/body
    }
  }

  // ...account protection + locale redirect...
}
```

### canonical 与 authz 应该放在哪里？

| 关注点 | 推荐位置 | 理由 |
|--------|----------|------|
| **Canonical** | `generateMetadata` / layout metadata | 属于渲染层，必须知道最终页面语义（rewrite 后的目标页面），与 HTML 一起输出。Edge 层只知道 URL 映射，不知道业务语义。 |
| **Authz（授权决策）** | Edge / Middleware | 未登录/无权限时应尽早拦截，避免打到应用服务器；但**只负责“是否放行”**，不处理业务授权规则。 |
| **Authz 业务规则** | API Route / Server Action / tRPC | 例如“该用户能否看该订单”，需要访问数据库，Edge 无法可靠完成。 |
| **Hreflang / sitemap** | Server Component metadata + `app/sitemap.ts` | 与 canonical 同源，确保爬虫拿到一致信号。 |

### canonical 具体写法（关键）

- **Rewrite 入口**（如 `/go/sale`）的 canonical 应指向自身 `/go/sale`，还是指向目标 `/campaigns/spring`？
  - **答：指向自身入口 `/go/sale`**。因为 rewrite 只是内部路由，对外是一个独立 URL；否则两个 URL 会互相竞争。
- **Redirect 入口**（如 `/old-pdp?id=123`）的 canonical：
  - 由于返回 `308`，爬虫不会解析 `/old-pdp` 的内容，canonical 不重要；target `/p/:id` 的 canonical 指向自己即可。

示例：

```tsx
// app/[locale]/campaigns/spring/page.tsx
export const metadata = {
  alternates: {
    canonical: '/go/sale',      // vanity 入口
    languages: { 'x-default': '/en/go/sale' },
  },
};

// app/[locale]/p/[id]/page.tsx
export async function generateMetadata({ params }: { params: { locale: string; id: string } }) {
  return {
    alternates: {
      canonical: `/${params.locale}/p/${params.id}`,
      languages: {
        'en-US': `/en/p/${params.id}`,
        'zh-CN': `/zh/p/${params.id}`,
      },
    },
  };
}
```

### 最终原则总结

1. **Rewrite 改内部路由，不改浏览器地址；Redirect 改浏览器地址。**
2. **Soft-404 的根源是“URL 与返回内容不匹配”**，用 302/308 让 URL 归位，而不是用 200 rewrite 藏内容。
3. **Locale 索引靠 `hreflang` + sitemap + 对爬虫停止盲目 302**，不要只靠 `Accept-Language`。
4. **canonical 在渲染层生成**，Edge 层只负责路由与轻量 authn；authz 决策下沉到业务服务。
