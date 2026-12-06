# Design: 社交新闻流（好友时间线）

> 编排：`cn-backend-design` · 状态：settled（MVP 单体可扛 + 三个深挖）  
> 假设可挑战：DAU ~5000 万；读远重于写；P99 刷 feed < 200ms  
> 图：[`social-news-feed-architecture.html`](./social-news-feed-architecture.html)

---

## 1. Problem & scope · `cn-backend-requirements-scoping`

**一句话：** 用户发帖（可带图/视频），好友在时间线上按时间倒序看到最近动态。

### Functional（核心 3 条）

1. **发帖** — 文本 + 可选媒体；写成功即有 durable `post_id`
2. **好友时间线** — 按时间倒序翻页刷好友最近帖（cursor）
3. **好友关系** — 互相关注/好友（MVP 假定已有；读写图用于 fan-out / merge）

### Non-functional

| 项 | 目标 |
|----|------|
| Scale | DAU **~5×10⁷**（可挑战）；读写比 **≫1** |
| Latency | 刷 feed **p99 < 200ms**（同区域） |
| Availability | 读路径 **99.9%**；写路径短暂降级可接受 |
| Consistency | Feed **最终一致**；作者 **read-your-writes**；好友可见目标见 §深挖 3 |
| Durability | 帖子元数据 **不可丢**（RPO≈0）；媒体上传完成前可失败重试 |
| Clients | 移动 + Web |

### Out of scope

排名/推荐算法、广告、评论/点赞深挖、全文搜索、推送通知、审核人审流水线、多活跨洲强一致、Stories/直播。

### Assumptions（可挑战）

- 「好友」= 对称关系；人均活跃好友度 **~200**（上限 ~5k）
- 每 DAU 约 **15** 次刷 feed、**0.25** 次发帖 → 读:写 ≈ **60:1**
- 约 **40%** 帖带媒体；图压缩后 ~200KB；短视频占媒体帖 ~15%、均 ~8MB
- 单区域为主；跨区仅为灾备/CDN 边缘
- **模块化单体**（一 deploy + 同仓 worker），水平扩实例；数据面可独立扩

---

## 2. Scale estimates · `cn-backend-back-of-the-envelope`

公式：`QPS = DAU × actions/day ÷ 86400`；peak ≈ **2×** avg。

| 量 | 数量级 | 含义 |
|----|--------|------|
| 读 feed avg / peak | **~8.7k / ~17k QPS** | 远超单 SQL 节点舒适区 → **缓存 + 预计算 feed 强制** |
| 写帖 avg / peak | **~145 / ~290 QPS** | 文本写单库尚可；fan-out 才是写热点 |
| Fan-out 插入 peak | **~290 × 200 ≈ 5.8×10⁴ /s** | 需队列削峰 + 批量写 timeline |
| 文本元数据 | ~**6 GB/天** | 可进关系/宽表 |
| 媒体 | ~**7 TB/天** → ~**2.5 PB/年** | **必须 blob，禁止进行存** |
| Timeline 索引（push） | ~**0.16 TB/天**（64B×度） | 按 viewer 分区 |
| Feed 热工作集 | 并发 ~1M × 50 条指针 ≈ **数 GB～十几 GB** | 进 Redis 集群 |

**数字强迫的结构：** 读路径 = 预计算 timeline + cache；写路径 = 同步落帖 + 异步 fan-out；媒体 = blob + CDN；单体只扛「应用逻辑」，不扛「媒体字节」和「5 万/秒 timeline 插入」于请求线程内。

---

## 3. API · `cn-backend-api-design`

协议默认 **REST/JSON**；游标分页；写带幂等键。

### `POST /v1/posts`

```http
Idempotency-Key: <client-uuid>
Content-Type: application/json

{
  "text": "周末爬山",
  "media_ids": ["m_01H…"],   // 先走直传拿到
  "visibility": "friends"
}
```

```json
{ "post_id": "p_01H…", "created_at": "2026-05-01T08:00:00Z", "status": "published" }
```

- 同步：校验、写 Post Store、入 fan-out 队列、写作者「自己的时间线」→ **read-your-writes**
- 媒体：`POST /v1/media/uploads` 拿 **presigned URL** → 客户端直传 blob → `POST /v1/media/{id}/complete`

### `GET /v1/feed?limit=20&cursor=…`

```json
{
  "items": [
    {
      "post_id": "p_…",
      "author_id": "u_…",
      "text": "…",
      "media": [{ "type": "image", "url": "https://cdn…/…", "width": 1080, "height": 1350 }],
      "created_at": "…"
    }
  ],
  "next_cursor": "eyJ0cyI6…",
  "freshness_ms": 1200
}
```

- Cursor = `(created_at, post_id)` 的 opaque token（keyset），禁止 offset
- 服务端：读 viewer 的 timeline 指针 → 批量 hydrate posts（cache-aside）→ 与「大 V pull 桶」归并

### 其他（薄）

- `POST /v1/friends` / `DELETE` — 改图；触发 timeline 回填/修剪任务（异步）
- `GET /v1/users/{id}/posts` — 个人页 pull（大 V 也走这条）

---

## 4. High-level design · 模块化单体

```
 Clients ──► CDN(媒体) · LB ──► FeedApp 单体(API 模块)
                                    │
                    ┌───────────────┼────────────────┐
                    ▼               ▼                ▼
              Post Store      Graph Store      Timeline Cache
              (shard by         (好友邻接)      (per-user ZSET)
               author_id)
                    │
                    └── enqueue ──► Queue ──► Fan-out Workers
                                              (同仓进程)
 Media: Client ─presign─► Blob Store ◄─pull─ CDN
```

| 组件 | 满足的需求/数字 |
|------|----------------|
| LB + 无状态 FeedApp 多实例 | ~17k 读 QPS 水平扩；单体模块：posts / feed / graph / media |
| Post Store（作者分区） | 帖子真相源；~290 写 QPS + 读 hydrate |
| Graph Store | fan-out 邻居列表；好友上限内可缓存 |
| Timeline Cache（Redis 类） | p99<200ms：一次 range + mget |
| Queue + Fan-out workers | 把 5.8×10⁴/s 插入移出请求路径；削峰、重试、DLQ |
| Blob + CDN | ~7 TB/天媒体；源站卸载与边缘延迟 |
| Snowflake/ULID | 跨实例有序 `post_id`，作 cursor 排序键 |

**为何先单体：** 一队、一致性边界少、发帖与入队可同事务/outbox；fan-out **进程**可先同仓扩副本。当 fan-out CPU/队列与 API 争资源，或团队要独立发布时，再拆 worker / feed 服务（→ `cn-backend-service-decomposition`）。

架构图：打开 [`social-news-feed-architecture.html`](./social-news-feed-architecture.html)。

---

## 5. Data model · `cn-backend-data-storage` · `cn-backend-sequencer`

### `posts`（真相源）

| 字段 | 说明 |
|------|------|
| `post_id` (PK, Snowflake/ULID) | 时间可排序 |
| `author_id` | **分区键** |
| `text`, `media_refs[]`, `created_at`, `visibility` | |
| `celebrity` 标志（或查作者粉丝数阈值） | 决定 push vs pull |

访问：按 `post_id` 点查；按 `author_id + created_at` 扫个人页。

### `friendships`

- `(user_a, user_b)` 双向边或两行有向边；按 `user_id` 分区
- 热点：大 V 的粉丝列表 **不**用于 push（见深挖 1）

### `timeline:{viewer_id}`（预计算）

- 结构：Sorted Set，score=`created_at`（或 snowflake），member=`post_id`（可带 `author_id` 短编码）
- 保留最近 N 条（如 1000）或 TTL 窗口；更老走「按好友 pull 回填」降级
- **不存**正文/媒体 URL — hydrate 时查 post cache

### `post_cache` / `media_meta`

- post 元数据 cache-aside，TTL + 写时失效
- 媒体只存 blob key + CDN URL 模板；字节在对象存储

---

## 6. Key decisions & trade-offs

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| **模块化单体 + 同仓 fan-out worker** | 少分布式税；发帖与入队易做 outbox；满足当前团队/延迟 | 部署耦合；worker 可拖垮 API 进程池若共池 | fan-out CPU 或发布节奏与 API 冲突 → 拆独立 worker 服务 |
| **Fan-out-on-write（普通人）+ pull（大 V）** | 读路径 ≈ 一次 ZRANGE，吃满 60:1 读多写少与 p99 | 写放大；不活跃用户浪费写；要维护 celebrity 阈值 | 单帖 fan-out 插入 > ~1e5 或作者粉丝 > 阈值（默认 10万）→ 该作者纯 pull |
| **Timeline 在 Redis + Post 在分片存储** | 热读内存级；真相源可持久扩展 | 双写一致窗口；Redis 内存成本；冷用户 miss | timeline 日增量或内存超预算 → 冷层（Cassandra/Dynamo 式）+ 热缓存 |
| **媒体：presign → Blob → CDN pull** | 避开 ~PB 级进 DB；源站卸载；上传不经 App | 上传链路更长；CDN 陈旧/鉴权（签名 URL） | 私密媒体需短时签名；热门对象加 origin shield |
| **Feed 最终一致 + 作者 read-your-writes** | 读延迟与可用性优先；实现简单 | 好友可能短时看不到新帖 | 产品要求「好友必现 < Xs」低于 fan-out p99 → 提高 worker / 或读时补拉作者最近帖 |

---

## 7. Failure modes & degradation · `cn-backend-resilience-failure`

| 依赖 | 用户感知 | 降级 | 恢复注意 |
|------|----------|------|----------|
| Fan-out worker / 队列积压 | 好友晚看到帖；作者仍可见 | 帖已落库；读路径可 **merge 好友最近 k 帖** 补偿 | 限速 drain；DLQ；禁无限重试放大 |
| Timeline cache 宕/冷 | 刷 feed 变慢或空 | 按好友列表 **pull 聚合**（限 fan-in，如最多 200 好友 × 各 1 页）并回填；超限则截断+提示 | single-flight；TTL jitter；禁止全员打爆 Post Store |
| Post Store 主库故障 | 发帖失败；旧 feed 仍可只读 | 读走副本/缓存（允许更旧）；写失败明确错误 | 防重试风暴；幂等键 |
| Blob / CDN | 图裂、视频卡 | 文案仍出；占位图；重试 CDN 备源 | origin shield；热 key 多副本 |
| Graph Store | 无法算邻居 | 拒绝发帖 fan-out 或延迟队列；读用缓存邻接 | 邻接列表本地/Redis 缓存 |

超时、bulkhead（媒体转码 vs feed 读分池）、限流（发帖/用户）默认开启。

---

## 8. Scale evolution · `cn-backend-scaling-evolution`

| 信号 | 下一步 |
|------|--------|
| Timeline 写 QPS 顶满 / Redis 内存告急 | 分层：热 Redis + 冷宽表；截断长度 |
| 大 V / 突发热帖占比升高 | 下调 celebrity 阈值；读路径归并优化（堆合并） |
| API 与 worker 资源争用 | 拆 fan-out 服务；队列分区按 `author_id` |
| 读 QPS 10× | feed cache 分片副本；多区域只读 + 本地缓存 |
| 需要独立团队节奏 | 按模块拆 posts / feed / media（先数据面，后服务面） |

当前第一瓶颈：**fan-out 写放大与大 V 尾部**，不是单体 API 本身。

---

## 9. 深挖 1 — 大 V（粉丝 5000 万）时 fan-out 怎么破

**被推翻的假设：** 「每个粉丝 inbox 都 push 一份」在粉丝 = 5×10⁷ 时，单帖 ≈ **5×10⁷ 次写入**；按 5×10⁴ inserts/s 也要约 **十几分钟**，且拖死队列，读侧还没受益。

**做法：混合（hybrid）**

1. **阈值：** 粉丝数（或最近活跃粉丝数）> **F**（建议从 1e5 起调）→ 标记 `celebrity`
2. **写路径：** 大 V 帖 **只写 Post Store + 作者自己的 timeline**；**不** fan-out 到粉丝 inbox
3. **读路径：**
   - 读普通好友预计算 timeline  
   - **额外** pull 用户关注的大 V 的最近帖（每人一条轻量「celebrity 指针」或读时查关注大 V 列表）  
   - **按** `created_at, post_id` **归并** 成一页
4. **活跃粉丝可选优化：** 对「在线/日活」子集做有限 push（仍远小于 5e7），其余 pull — 仅当延迟 SLA 逼近时再上
5. **热 key：** 大 V 主页与最近帖列表做多副本缓存；禁止单 key 打满一分片

**不变的部分：** 普通人仍 push — 保住 60:1 下的读延迟。

---

## 10. 深挖 2 — 图/视频：存储与分发（blob + CDN）

**被推翻的假设：** 「帖子行里塞 blob / App 服务器中转上传」——日增量 ~TB、年 ~PB，会撑爆行存与 App 带宽。

**链路**

1. 客户端申请上传 → API 校验配额 → 返回 **presigned PUT**（短 TTL）+ `media_id`
2. 直传 **Blob Store**（图单 PUT；视频 **multipart/resumable**）
3. `complete` 后入转码队列（多分辨率、封面）；原件 hot，派生产物写回 blob
4. Feed hydrate 只下发 **CDN URL**（指纹路径或版本参数）；客户端 **不**打源站
5. CDN：**origin-pull** + 长 TTL（内容寻址/不可变 key）；热门加 **origin shield** 防回源踩踏
6. 私密帖：CDN 用 **短时签名 URL** 或 cookie 鉴权；公开帖可公共读

**为何不进 Post Store：** 对象写一次读多次、无内部查询；元数据（宽高、时长、key）进 DB/缓存即可（→ `cn-backend-blob-store` + `cn-backend-content-delivery`）。

---

## 11. 深挖 3 — 一致性：好友刚发的帖，多久必须可见

**产品分层（建议默认，可挑战）：**

| 读者 | 保证 | 目标延迟 |
|------|------|----------|
| 作者自己 | **Read-your-writes** | 发帖响应返回后刷新即可见（同步写本人 timeline） |
| 普通好友 | **Eventual** | **p99 ≤ 5s** 出现在 inbox（fan-out 队列+worker SLO） |
| 大 V 粉丝 | **Read-time pull** | 刷 feed 当次请求可见（无 fan-out 等待） |
| 跨区域好友 | Eventual | 允许再加复制延迟（若仅单区域写，则≈上列） |

**实现要点**

- 发帖成功 ≠ 全局可见；响应可带 `visibility: "propagating"`，客户端乐观插入自己的 UI
- 监控：**post_to_feed_lag**（入队时间 → 某抽样粉丝 timeline 可见）
- 若产品改为「好友必须 < 1s」：提高 fan-out 并行、批量 pipeline、或对在线好友同步写一小段 — **成本陡增**，并重审大 V 阈值
- 不采用全局强一致 quorum 读 feed：与 p99<200ms 和 17k QPS 冲突

**CAP 选择：** 分区时优先 **读可用 + 略旧 feed**，而不是卡住刷帖。

---

## 12. Observability（覆盖扫描）

- SLO：feed 读 p99、发帖成功率和 p99、`post_to_feed_lag` p99、CDN 回源率、队列深度、DLQ
- 日志/追踪：`post_id` / `viewer_id` 贯通；fan-out 按 `author_id` 分区可观测
- **显式推迟：** 全文搜索、点赞分片计数、多区域 active-active — 不在本设计展开

---

## 13. Open questions

- 好友度分布与大 V 占比真实值（决定 F 阈值与 Redis 容量）
- 视频是否必须首帧前转码完成才可出现在 feed（还是先发后换 URL）
- 法规：媒体驻留地、删除/被遗忘权对 CDN purge 的 SLA
- 是否要「仅互关可见」以外的圈子/黑名单（影响 fan-out 过滤点）

---

### Validation

- [x] §6 每行有 Worsens 与触发条件
- [x] §2 有单位与假设
- [x] §7 关键依赖有降级路径
- [x] §4 组件对齐 §1–§2
- [x] 覆盖扫描：媒体 / ID / 日志 SLO 已写；搜索/计数显式推迟

---

### 质量自检（failure-modes 维度，0–5）

| 维度 | 分 | 备注 |
|------|----|------|
| Fundamentals | 5 | 最终一致 + RYW + 大 V pull 说清 |
| Building blocks | 5 | cache/queue/blob/CDN 压力行为有对应 |
| Requirements | 5 | 功能/非功能/out-of-scope 齐全 |
| Trade-offs | 5 | 决策表完整 |
| Numbers | 5 | QPS/存储/fan-out 数量级 |
| Failure | 5 | 降级表 |
| Collaboration | 4 | 假设标了可挑战；若 DAU/好友度被改需重算 fan-out |

**最弱一环：** 大 V 与突发热帖下的 **读侧归并 + 热 key**，以及 fan-out 滞后突破 5s 时的产品承诺——监控 `post_to_feed_lag` 与 celebrity 比例，超阈先调阈值/扩 worker，而不是先拆微服务。
