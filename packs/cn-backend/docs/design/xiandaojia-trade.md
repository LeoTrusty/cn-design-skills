# Design: 鲜到家 · C 端生鲜交易核心链路

> 编排：`cn-backend-design` · 状态：settled（模块化单体 + 库存/支付异步边界）  
> 假设可挑战：DAU ~200 万；大促峰值下单 **2k TPS**；读远重于写  
> 对齐前端：[`xiandaojia-consumer-shop.md`](../../../cn-frontend/docs/design/xiandaojia-consumer-shop.md)  
> 图：[`xiandaojia-trade-architecture.html`](./xiandaojia-trade-architecture.html)

---

## 1. Problem & scope · `cn-backend-requirements-scoping`

**一句话：** 同城生鲜「鲜到家」——用户浏览/搜索商品、加购下单、支付后按仓拣货并在配送时段履约；库存不超卖；可查「我的订单」；支持秒杀、多仓拆单与售后退款回补。

### Functional（核心）

1. **逛购：** 分类/列表浏览、搜索入口、商品详情（价/库存展示/加购）
2. **成交：** 购物车 → 下单（地址 + 配送时段）→ 调起三方支付 → **支付回调**落账
3. **履约：** 按仓拣货 → 配送时段出库；订单状态可查
4. **库存与售后：** 下单预占、支付确认、超时释放；售后退款与库存回补

### Non-functional

| 项 | 目标 |
|----|------|
| Scale | DAU **~2×10⁶**；大促下单峰值 **2k TPS**（用户给定，可挑战）；日常读:写 ≫ 1 |
| Latency | 商品详情 **p99 < 150ms**；下单接口 **p99 < 300ms**（不含三方支付页） |
| Availability | 读路径 **99.9%**（可降级陈旧库存展示）；下单/支付回调 **不可静默丢单** |
| Consistency | **库存不超卖**（预占原子）；支付成功 ↔ 订单/库存 **最终一致**（可对账）；展示价库存可秒级陈旧 |
| Durability | 订单/支付流水/库存账本 **不可丢**（RPO≈0）；回调至少一次 + 幂等 |
| Clients | 移动 Web 优先（与前端一致）；鉴权后结算/订单 |

### Out of scope

完整推荐系统/排序模型、搜索引擎内部（倒排/召回）、预售/定金尾款、跨境/多币种、供应商结算、完整 WMS/运力调度算法、会员积分细则、直播带货、跨城中心仓干线（MVP 按**同城前置仓**）。

### Assumptions（可挑战）

| 项 | 假设 |
|----|------|
| 仓模型 | **多仓 / 同城前置仓**；一单可拆多仓履约单；用户下单时已定履约城市 |
| 预售 | **不做**；现货 + 配送时段 |
| 扣减时机 | **下单预占（hold）** → 支付成功 **confirm** → 超时/取消 **release**；购物车不加锁库存 |
| 幂等 | 下单：`Idempotency-Key`；支付回调：`payment_txn_id`；退款：`refund_id` |
| 搜索/推荐 | **边界外系统**：只约定「SKU ID 列表 + 轻量字段」接口，本设计不展开 |
| 部署 | **模块化单体**一 deploy + 同仓 worker；库存热路径用 Redis；数据可按域分库 |
| 支付 | 微信/支付宝类异步回调 + 主动查单对账 |

---

## 2. Scale estimates · `cn-backend-back-of-the-envelope`

公式：`QPS = DAU × actions/day ÷ 86400`。日常 peak ≈ **3×** avg；大促写峰值用用户给定 **2k TPS**（远高于日常 BOTEC）。

| 量 | 数量级 | 含义 |
|----|--------|------|
| 读（列表/PDP/搜索入口）avg / peak | **~700 / ~2k QPS**（假设 ~30 次读动作/DAU） | 单 SQL 节点临界；**PDP 必须缓存**才能稳 p99&lt;150ms |
| 下单日常 avg | **~10–60 QPS**（转化假设可挑战） | 单库可扛；问题在大促与热点 SKU |
| **大促下单 peak** | **2k TPS** | 超单节点 SQL 舒适区 → 写路径要 **短事务 + Redis 预占 + 队列削峰（秒杀）** |
| 支付回调 | ≈ 下单成功量级，突发重试可 **2–5×** | 必须幂等 + 限流；对账补洞 |
| 订单存储 | ~10⁵–10⁶ 单/天 × ~2KB → **百 MB～数 GB/天** | 按 `user_id` 分区即可多年 |
| 商品图 | 与交易解耦 | Blob + CDN（前端已假定）；本设计不扛字节 |
| 热点 SKU | 秒杀时单 key 可能吃满 2k 写 | **分桶库存 / 独立秒杀通道**，禁止打穿订单主库行锁 |

**数字强迫的结构：** 读 = 商品缓存 +（可选）CDN/ISR；写 = Redis 原子预占 + 订单库短事务；支付/履约/售后 = 队列 + 幂等消费者；秒杀 = 与普通下单隔离的限流通道。

---

## 3. API · `cn-backend-api-design`

协议默认 **REST/JSON**；列表 cursor 分页；写带幂等键。

### 浏览 / 详情（读）

`GET /v1/catalog/skus/{sku_id}`

```json
{
  "sku_id": "s_01H…",
  "title": "红颜草莓 250g",
  "price_cent": 1290,
  "currency": "CNY",
  "stock_hint": "in_stock",
  "warehouse_ids": ["wh_hd", "wh_cy"],
  "media": [{ "url": "https://cdn…/…", "w": 800, "h": 800 }]
}
```

- `stock_hint` 来自缓存，允许秒级不准；真实以预占为准  
- 搜索：`GET /v1/search?q=&cursor=` → **Search 域**返回 `sku_ids[]`，本服务 hydrate  
- 推荐：`GET /v1/reco/home` → **Reco 域**返回 `sku_ids[]`（失败则前端隐藏区块）

### 加购

`PUT /v1/cart`（登录）或客户端本地车；**不扣库存**。

### 下单

`POST /v1/orders`

```http
Idempotency-Key: <client-uuid>
Content-Type: application/json

{
  "address_id": "a_…",
  "slot_id": "2026-05-01T18:00+08_wh_hd",
  "lines": [{ "sku_id": "s_…", "qty": 2 }],
  "channel": "normal"   // or "seckill"
}
```

```json
{
  "order_id": "o_01H…",
  "status": "pending_payment",
  "pay_deadline_at": "…",
  "splits": [
    { "fulfillment_id": "f_…", "warehouse_id": "wh_hd", "lines": [{ "sku_id": "s_…", "qty": 2 }] }
  ],
  "pay": { "channel": "wechat", "prepay_payload": { } }
}
```

- 同步路径：幂等查重 → 分仓分配 → **库存 hold** → 写订单 `pending_payment` → 返回支付参数  
- 任一行 hold 失败：整单失败（结算页已展示可售量；不做「静默少发」）

### 支付回调（三方 → 我方）

`POST /v1/payments/callbacks/{channel}`

- 验签 → 以 `payment_txn_id` 幂等 → 订单 `paid` → 库存 **confirm** → 发履约事件  
- 重复回调：同结果 200；乱序（先退款后支付）靠状态机拒绝非法迁移

### 我的订单

`GET /v1/me/orders?cursor=` / `GET /v1/me/orders/{order_id}`  
- 按 `user_id` 查主库或只读副本；状态含子履约单

### 售后

`POST /v1/orders/{order_id}/refunds` + `Idempotency-Key`  
→ 创建售后单 → 异步退款 saga（见深挖 3）

---

## 4. High-level design · 模块化单体

```
 Clients ──► CDN(图) · LB/API Gateway ──► TradeApp 单体
                 │                         │
                 │         ┌───────────────┼──────────────────┐
                 │         ▼               ▼                  ▼
                 │   Catalog Cache    Order Store        Inventory Redis
                 │   (SKU/PDP)      (user 分区)         (wh+sku 原子)
                 │         │               │                  │
                 │         │               └── outbox ──► Queue ──► Workers
                 │         │                    (支付确认后履约 / 超时释放 / 退款)
                 │         ▼
                 │   Search / Reco（边界：只换 sku_ids）
                 └── Pay Provider（异步回调 + 查单）
```

| 组件 | 满足的需求/数字 |
|------|----------------|
| LB + 无状态 TradeApp ×N | 读 ~2k、写峰值 2k 水平扩；模块：catalog / cart / order / inventory / payment / fulfillment / aftersale |
| Catalog Cache（Redis） | PDP p99&lt;150ms；写价/库存变更失效或短 TTL |
| Inventory Redis + Lua | 防超卖；hold/confirm/release 原子；热点可分桶 |
| Order Store（SQL，`user_id` 分区） | 订单真相源 + 状态机；短事务 |
| Idempotency / Payment txn 表 | 下单与回调安全重试 |
| Queue + Workers | 支付后履约、超时关单、退款回补、对账；削峰与重试 |
| Search / Reco（外域） | 交易域只 hydrate，避免拖进整套检索 |
| Pay Provider | 收款/退款；我方以回调+查单最终一致 |
| Blob + CDN | 商品图；不经交易库 |

**为何先单体：** 一队、下单需本地编排「分仓 + hold + 写单」；用 **模块边界 + outbox** 保留拆服务期权。当库存集群与 API 争资源、或支付/履约团队独立发布时，再拆 Inventory / Fulfillment worker（→ `cn-backend-service-decomposition`）。

架构图：打开 [`xiandaojia-trade-architecture.html`](./xiandaojia-trade-architecture.html)。

---

## 5. Data model · `cn-backend-data-storage` · `cn-backend-sequencer`

### `orders`（真相源）

| 字段 | 说明 |
|------|------|
| `order_id` (PK, ULID/Snowflake) | 时间可排序 |
| `user_id` | **分区键**；「我的订单」访问路径 |
| `status` | 见状态机 |
| `pay_deadline_at`, `slot_id`, `address_snapshot` | 履约与关单 |
| `amount_cent`, `currency` | |
| `idempotency_key` | UNIQUE(`user_id`, key) |
| `channel` | `normal` / `seckill` |

### `fulfillments`（拆单后的仓维度履约单）

| 字段 | 说明 |
|------|------|
| `fulfillment_id`, `order_id`, `warehouse_id` | |
| `status` | `pending_pick` → `picking` → `out_for_delivery` → `delivered` / `cancelled` |
| `lines[]` | sku, qty, pick_qty |

### `order_lines`

`order_id, sku_id, qty, price_cent, warehouse_id`（分配结果落库）

### 库存

**Redis（热路径，权威用于防超卖）：**

- Key：`inv:{warehouse_id}:{sku_id}` → 可售整数  
- Hold：`hold:{order_id}` → hash(sku_wh → qty) + TTL（略长于支付超时）  
- 秒杀分桶：`inv:{wh}:{sku}:b{0..N-1}`，预占时随机/哈希选桶  

**SQL `inventory_ledger`（耐久账本）：**  
异步或同步双写流水：`delta, reason(hold/confirm/release/restock/adjust), ref_id`；日对账 Redis ↔ ledger ↔ 实物盘点。

### `payments` / `refunds`

- `payment_txn_id` UNIQUE；`order_id`；`status`  
- `refund_id` UNIQUE；与支付、库存回补 ref 关联  

### 商品缓存

`sku:{id}` JSON；TTL 30–120s + 写时删；`stock_hint` 可更短或由库存变更 pub 失效。

---

## 6. Key decisions & trade-offs

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| **模块化单体 + 同仓 async workers** | 下单编排无跨服务 2PC；满足一队与 &lt;300ms 下单 | 部署耦合；worker 与 API 争 CPU/连接池 | 库存/履约独立扩或发布冲突 → 拆进程/服务 |
| **下单 hold + 支付 confirm**（非支付后才扣） | 防超卖且支付页期间库存被占住；与「最终一致」兼容 | 未支付占用库存；要超时释放与对账 | 超卖成本 ≪ 弃购占用 → 可改为支付成功再扣（接受短超卖窗口需补偿） |
| **Redis Lua 原子库存 + SQL 订单/账本** | 2k TPS 热点可扛；订单 ACID 状态机 | 双存储一致窗口；Redis 运维与内存 | 单仓单 SKU 写仍打满 → 分桶/秒杀隔离；或库存上分布式强一致库 |
| **跨仓/支付/履约用 Saga + outbox**（非 2PC） | 可用性别支付与拣货；符合「支付↔订单最终一致」 | 短暂中间态；要补偿与对账 | 法规要求强原子且吞吐允许 → 缩小事务边界，仍避免跨区域 2PC |
| **搜索/推荐只换 sku_ids** | 交易域稳定；PDP/下单 SLA 不被检索拖死 | hydrate 多一跳；列表一致性靠缓存 | 搜推要强一致价库存进索引 → 订 CDC 契约，仍不把模型塞进交易库 |
| **秒杀独立通道（token + 分桶）** | 万人抢单不打穿订单库与普通购物 | 两套下单路径；运营要预热库存 | 峰值 &lt; ~200 TPS 且无热点 → 可退回普通 hold |

---

## 7. 订单状态机 · 幂等 · 支付回调

### 状态机（父订单）

```
created/pending_payment → paid → fulfilling → completed
         │                  │         │
         └─► cancelled      ├─► refunding → refunded（全额）
         (超时/用户取消)     └─► partial_refunded
```

子履约单独立：`pending_pick → picking → out_for_delivery → delivered | cancelled`。  
**非法迁移拒绝**（例如 `cancelled` ← 已 `paid` 只能走退款）。

### 下单幂等

1. 客户端 `Idempotency-Key`  
2. 服务端 `UNIQUE(user_id, key)`：首请求落单；重试返回同一 `order_id` + 同一支付参数  
3. Key TTL ≥ 支付窗口（如 24h）

### 支付回调重试（at-least-once）

1. 验签失败 → 4xx，不重试有效载荷  
2. 以 `payment_txn_id` 插入支付单：冲突则返回成功（幂等）  
3. 驱动订单 `pending_payment → paid`（CAS/乐观版本）  
4. 库存 hold → confirm；发 `OrderPaid` outbox  
5. 本地步骤失败：保持可重入（回调再来 / 主动 **查单对账 job** 补驱动）  
6. 限流 + 退避；毒消息进 DLQ；**禁止**无幂等裸重试放大

支付成功但回调丢失：依赖 **定时查单**（按 `pending_payment` 且已过创建时间）拉齐——这是「最终一致」的主兜底。

---

## 8. Failure modes & degradation · `cn-backend-resilience-failure`

| 依赖 | 用户感知 | 降级 | 恢复注意 |
|------|----------|------|----------|
| Catalog Cache 冷/宕 | PDP 变慢 | 回源 DB + 单飞；可返回略旧价 | TTL jitter；禁击穿；热点 SKU 本地 L1 |
| Inventory Redis 故障 | 下单失败 | **fail-closed**（不许超卖）；展示「繁忙」 | 禁切换到「只信缓存展示库存」下单 |
| Order Store 主库 | 无法下单/改状态 | 读订单走副本；写明确失败 | 幂等键防重试双单 |
| 支付回调风暴 | 延迟入账 | 限流 + 幂等；查单补洞 | 半开熔断；DLQ |
| Queue / worker 积压 | 拣货晚、关单晚 | 订单已 paid 可见；履约延迟提示 | 告警 lag；扩 worker；禁无限重试 |
| Search / Reco | 搜不到 / 无猜你喜欢 | 分类浏览兜底；隐藏推荐区块 | 熔断外域，保护交易 |
| 单仓缺货（履约中） | 部分商品取消 | 子单取消 + 自动退款 saga + 回补 | 见深挖 2/3 |

超时、bulkhead（读目录 vs 写订单 vs 回调分池）、按用户/IP/秒杀活动限流默认开启。

---

## 9. Scale evolution · `cn-backend-scaling-evolution`

| 信号 | 下一步 |
|------|--------|
| 普通下单 p99 &gt; 300ms 或订单库 CPU 打满 | 缩短事务（先 hold 再异步写非关键）；`user_id` 分片 |
| 单 SKU Redis 热点 | 分桶 N↑；秒杀通道；本地令牌 |
| 回调/关单 lag | 扩支付/超时 worker；分区 key=`order_id` |
| 读 QPS 10× | 缓存副本；PDP 边缘缓存；更多只读副本 |
| 多团队独立节奏 | 先拆 Inventory + Payment worker，再拆 Fulfillment |

当前第一瓶颈：**热点 SKU 库存键 + 大促写放大**，不是日常平均 QPS。

---

## 10. 深挖 1 — 万人抢同一 SKU 秒杀

**被推翻的假设：** 「所有流量走同一 `POST /v1/orders` + 单 key `inv:{wh}:{sku}`」在万人并发时会：打满网关、打穿订单库连接、单 Redis key 成为热点。

**做法：隔离 + 削峰 + 分桶**

1. **活动预热：** 运营写入秒杀库存到分桶 `b0..bN-1`（Σ 桶 = 可售）；普通可售与秒杀池隔离，防刷穿日常库存  
2. **入口令牌：** 独立 `POST /v1/seckill/token`（或网关排队）；通过者才允许 `channel=seckill` 下单；令牌数 ≈ 库存 × 小倍数  
3. **下单：** 持令牌 → 随机桶 Lua DECR → 成功再写订单（与普通同状态机，标记 `channel=seckill`）  
4. **失败快：** 无令牌/无库存直接 409；不做购物车、不做多仓复杂拆单（秒杀 SKU 绑单仓）  
5. **读：** 活动页强缓存；库存展示用近似值或「仍可抢」布尔，不实时精确到个  

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| 秒杀分桶 + 令牌门闸 | 把 万人并发收成 ≈库存级写；保护订单库 | 可能「有令牌无库存」或桶间不均 | 不均严重 → 动态再平衡；库存极大且无热点 → 可减桶 |

---

## 11. 深挖 2 — 多仓拆单 + 部分缺货履约

**分配（下单时）：**

1. 输入：用户地址 → 候选仓集合（同城覆盖）+ 各仓 `inv`  
2. 策略（可挑战）：**同仓优先聚合** → 不足再近仓补货；最小化拆单数  
3. 输出：`fulfillments[]`；全部 hold 成功才建单；否则整单失败并释放已 hold（Lua/事务补偿）

**结算页部分无货：** API 返回 `unavailable_lines`，由前端改 qty；**不**在未确认时建部分单（生鲜信任优先）。

**拣货中部分缺货（实拣 &lt; 应拣）：**

1. 子履约单标记短拣行 → `cancelled` 该行  
2. 父单金额重算 → 触发 **自动退款**（未发货部分）  
3. 库存：短拣对应 **confirm 数量下调** 或 `adjust` 流水；实物以仓实盘为准  
4. 用户侧：订单详情展示「部分发货 / 部分退款」；其余子单继续配送时段履约  

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| 下单全有或全无；履约允许部分取消+退款 | 成交时预期清晰；仓内损耗可补偿 | 体验上「付了却少件」依赖退款时效 | 产品接受「最优努力成交」→ 结算可建部分单并明示 |

---

## 12. 深挖 3 — 售后退款与库存回补一致性

**Saga（at-least-once + 幂等）：**

```
RefundRequested → Payment.Refund(refund_id)
                → (成功) Inventory.Restock(ref=refund_id)  // 仅未出库或已入库退回
                → Order 状态更新
```

**规则：**

| 场景 | 钱 | 库存 |
|------|----|------|
| 未发货取消 / 支付后关单 | 退款 | **release/restock** 预占 |
| 已出库退货 | 退款（收货质检后） | **仓确认收货后** restock |
| 退款成功、restock 失败 | 钱已退 | outbox 重试 restock；对账告警；**不自动再扣用户** |
| 退款失败 | 不改库存 | 可重试退款；状态停在 `refunding` |

**不变式：** `refund_id` 维度：退款至多成功一次；restock 至多一次（ledger UNIQUE ref）。宁可短暂「钱退了货未加回」也不可「货加回了钱没退」导致资金风险——**资金步骤成功后再回补**；回补失败靠任务重试。

与支付回调对称：售后也依赖 **主动查退款单** 补齐最终态。

---

## 13. Open questions

- 弃购占用是否过高 → 是否缩短支付超时或改为「支付成功扣减 + 超卖补偿」  
- 分仓策略权重（距离 / 库存 / 产能）与时段产能上限是否进 MVP  
- 秒杀是否要「仅 App/验证码」等人机策略（偏安全，非交易结构）  
- 订单库分片触发阈值：写 QPS、数据量、还是团队边界  

---

### Validation

- [x] §6 / 深挖每行有 Worsens 与 Change it when  
- [x] §2 带单位与假设  
- [x] §8 关键依赖有降级（库存 fail-closed）  
- [x] §4 组件能追溯到 §1–§2  
- [x] 搜索/媒体/ID/对账：搜索边界化；图走 CDN；ULID；回调+查单 SLO 已点到  

### 最弱一环 & 10×

**最弱一环：** 热点 SKU 的 **库存热 key + 下单同步编排**（hold + 写单）。日常读缓存可扩；大促/秒杀若未走分桶与令牌，会先在库存 Redis 单键与订单库连接池上熔化。

**大促再 10×（≈20k 下单 TPS）会先崩：**  
1) 未隔离的普通下单通道与单桶库存；2) 订单主库写与连接耗尽；3) 支付回调/查单风暴拖垮支付模块线程池。  
**先动手：** 秒杀/大促流量调度到令牌队列 + 库存分桶、订单库按 `user_id` 分片、回调与对账 worker 独立扩容并硬限流。
