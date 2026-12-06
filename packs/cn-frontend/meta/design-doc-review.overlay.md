# design-doc-review overlay — cn-frontend

评分由 `meta/design-doc-review/SKILL.md` 加载。此处只放 **Web/FE 特化**闸；家族 Clarify/Stress/Pivot 等见 core。

## Quantify dimensions

对齐 `REASONING-LOOP` frontend 行 + `cn-fe-ux-budget`：LCP/INP/CLS（或等价）、关键路由 JS、关键 API p95、设备/网络假设。

## Compose gates

| 检查项 | Pass 标准 | 典型失败 | When required |
|--------|-----------|----------|---------------|
| Heading provenance | 章节标题含 owning `cn-fe-*` | 无 skill 标签 | 该 pack 定稿/回复 |
| 状态三分 | URL \| client \| server cache；禁实体镜像进 client store | `setState(query.data)` 进 Zustand | 有远程+UI |
| Catalog + Interaction map | `cn-fe-data-fetching` A+B 表；BFF=skip 仍列 ops；无孤儿 op | 「用了 Query」散文 | 有远程 IO |
| 首屏 RTT 故事* | 多资源可收录首屏：loader-join 和/或屏形聚合闭合 Quantify；BFF=skip 须证明非客户端瀑布 | 自称过预算却串 product+stock+… 客户端拼 | 有公共首屏 HTML |
| SEO / 私有边界* | 可收录壳 vs client/noindex 个性写清 | 个性化进公共 ISR HTML | 有公共可收录页 |
| 交互相 ≠ 域状态* | submitting/reconciling vs `order.status` 分离；超时→reconciling 有表 | 合成一个 status；超时重回可点支付 | 有多步写/支付 |
| 成交意图校验轴* | 下单前有 quote/应付/库存再确认（或显式 N/A + 理由） | 静默删 quote 类步且无 Change-it | 有结算/支付 |
| 空/错/拒表 | 分旅程/分屏表（空\|错\|拒） | 仅快乐路径名 + 文末括号罗列 | MVP 旅程在范围内 |
| Pass-1 决策锁 | 开放式定稿有独立 Decision 锁（再填细节） | 边写 catalog 边改交付形状 | 开放式 / 多积木 |

\* 范围内强制。不规定必须叫 BFF 或固定 path。

## Hot decision axes（delta 优先扫）

1. 交付形状（单 app / zones / MF）  
2. 公共 HTML 策略（SSR/ISR/CSR）与个性化边界  
3. BFF vs RSC join vs Direct domain（及首屏 round-trip 闭合方式）  
4. 列表加载（cursor / load-more / infinite）  
5. 游客车 vs 服务端车权威与登录 merge  
6. 结算/支付：成交意图校验（quote 等）、幂等、reconciling、外跳/嵌入  
7. Edge/Proxy 乐观门 vs DAL 权威 authz  
8. Server-state 新鲜度家族（价库 vs 目录 vs SEO HTML）  
9. Flag 类与失败默认（非 authz）  
10. 缓存层归属（CDN HTML / Query / SW）  
11. 筛选/排序是否进 URL  
12. 残壳 settled：A 恢复先验 vs B greenfield（status 是否已改 draft/supersede）

## Inconsistency heuristics

- flag 文案 fail-open/closed 与「藏区块」语义冲突  
- product `id` vs `skuId` 混用无映射  
- queryKey 字段 ⊃/⊄ 请求参数  
- `place` 与 `payment.begin` 双路径未消歧  
- Weakest 谈价一致 / SEO 缓存却砍 checkout quote、对账或公共 HTML 价  
- Clarify 已写 ISR/SWR/个性化张力，Weakest 只写对账双付且不提缓存×新鲜度  
- Quantify 相对域默认门无据收紧（如关键 JS 突然 −30% KB）  
- BFF=skip + 多 domain 客户端串行拼可收录首屏，却宣称 API/LCP 预算已过  
- settled 残壳 + delta「先前无 Decision → add」

## Skills composed prefix

`cn-fe-*`（编排器记为 `cn-frontend-design`）
