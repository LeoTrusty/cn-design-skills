# admin-dashboard — baseline

Source: baseline subagent `e0568c3a-513c-4585-b56d-e3dcc5c7bb94` (kimi-k2.7-code). No pack access.

## Turn 1：React 管理后台前端设计

### 1. 页面结构与组件

```
AdminDashboard
├── Header
├── KPI 卡片区（4 张卡片）
├── Filter 工具栏
│   ├── 搜索框（订单号/客户名）
│   ├── 状态下拉（多选：待处理、已发货、已完成等）
│   └── 日期范围选择器
├── 订单表格（虚拟滚动）
└── 订单详情抽屉（右侧滑出）
```

### 2. 技术栈

- **React 18+** + **TypeScript**
- **样式**：Tailwind CSS / CSS Modules
- **表格**：TanStack Table + `@tanstack/react-virtual` 做虚拟滚动
- **数据获取**：TanStack Query（React Query）或 SWR，做缓存、重试、去重
- **路由**：React Router / Next.js Router
- **状态**：URL 作为过滤与抽屉状态的单一数据源，React state 只保存临时输入

### 3. 数据流

```
URL query params ──> 解析为 FilterState ──> 触发 Query
                                           │
                                           ▼
                        Server/Worker 过滤后返回订单子集
                                           │
                                           ▼
                              虚拟表格渲染可见行
                                           │
                                           ▼
                       点击行 -> URL 添加 orderId -> 右侧抽屉打开
```

### 4. 表格设计

- 列：订单号、客户、下单时间、状态、金额、操作列
- 行高固定 **48 px**
- 可排序、可横向滚动
- 选中行高亮，通过 URL `?orderId=xxx` 保持“打开某条详情”的状态

### 5. 抽屉设计

- 宽度 **480 px**，右侧滑入，支持 ESC / 蒙层关闭
- 内容分 Tab：订单商品、物流时间线、客户信息、备注
- 独立请求 `/orders/:id`，Suspense + Skeleton

### 6. KPI 卡片

每张卡独立请求：

| 卡片 | 指标 | 来源 |
|---|---|---|
| 总订单数 | `totalOrders` | `/kpis/total-orders` |
| 今日营收 | `todayRevenue` | `/kpis/revenue` |
| 待处理订单 | `pendingOrders` | `/kpis/pending` |
| 平均客单价 | `avgOrderValue` | `/kpis/aov` |

- 使用 Suspense fallback 做骨架屏
- 每张卡外包裹独立 Error Boundary，单张失败不影响整张表

---

## Turn 2：50k 行过滤卡顿与 INP ≈ 400 ms 优化

### 1. 最先崩在哪里？

1. **输入事件阻塞主线程**：每次按键都同步跑完整套 `filter + sort + React 渲染 50k 行`。
2. **全量 DOM 渲染**：50k 行即使只改 filter，也会创建/更新大量 DOM 节点。
3. **布局抖动**：如果列宽由内容自适应，React 反复测量宽度，触发 reflow。
4. **状态更新未切分**：没有使用 `startTransition` / `useDeferredValue`，输入框 UI 也被拖慢。

### 2. 修改方案

#### a. 输入层：防抖 + 低优先级更新

- 搜索框本地状态立即更新（保证光标不卡），真正的过滤状态用 `useDeferredValue` 或 `startTransition` 延迟。
- 防抖 **250 ms**（对纯搜索）或 **150 ms**（对下拉状态）。

#### b. 虚拟化表格

- 固定行高 **48 px**。
- 可视区高度按 **800 px** 算，最多约 **17 行**；加上 overscan **5 行**，只渲染约 **25 行** DOM。
- 使用 `@tanstack/react-virtual`，滚动时只更新偏移量，不复用行组件。

#### c. 过滤与排序移到 Web Worker

```js
// 主线程
const worker = new Worker('/workers/orderFilter.worker.js')

onFilterChange = (filters) => {
  worker.postMessage({ orders: rawOrders, filters })
}

worker.onmessage = (e) => {
  startTransition(() => setFilteredIds(e.data.ids))
}
```

- Worker 内部只返回匹配行的 `id` 数组，避免序列化整条数据。
- 如果数据已分页，则只在 Worker 里跑当前页 **5k 条** 以内的过滤。

#### d. 渲染层优化

- 每一行用 `React.memo`，props 比较用自定义函数。
- 列表容器加 `contain: layout paint`。
- 行元素加 `content-visibility: auto; contain-intrinsic-size: 48px`。

#### e. 把长任务切碎

- 如果主线程仍需过滤，把大数组切成 **每 5k 条一段**，用 `scheduler` 或 `setTimeout(0)` 让出主线程。
- 单段执行目标 **< 50 ms**，保证 INP 任务块不超标。

#### f. 必要时回退服务端过滤

- 若过滤后仍 > **200 ms**，把过滤逻辑交给后端 `/orders?search=...&status=...`。
- 但虚拟化本身已经解决渲染瓶颈，通常先保留客户端过滤。

### 3. 目标数值

| 指标 | 当前 | 目标 |
|---|---|---|
| INP | ~400 ms | < 200 ms |
| 输入延迟 | 明显卡顿 | < 50 ms |
| 单次过滤任务 | 阻塞主线程 | 拆成 < 50 ms 片段 |
| 同时渲染 DOM 行数 | 50k | ~25 |
| Worker/主线程数据量 | 完整对象 | 仅 id 数组 |

---

## Turn 3：可分享过滤视图与 KPI 独立容错

### 1. 可分享、刷新不丢的过滤视图

**URL 作为唯一数据源：**

```
/orders?search=ABC123&status=pending,shipped&from=2026-11-01&to=2026-11-30&sort=date&order=desc&drawer=ORD-8888
```

实现：

- 组件初始化时从 `URLSearchParams` 解析 `FilterState`。
- 用户修改过滤条件时调用 `history.replaceState` / `setSearchParams`。
- 避免仅把 filter 存在 `useState` 或 localStorage 里。
- 可额外在 `localStorage` 保存“最后一次使用的视图”作为 UX 辅助，但 URL 是主来源。

序列化规则：

| 参数 | 示例 | 说明 |
|---|---|---|
| `search` | `ABC123` | 搜索文本 |
| `status` | `pending,shipped` | 多选用逗号拼接 |
| `from` / `to` | `2026-11-01` | 日期 ISO |
| `sort` / `order` | `date,desc` | 排序字段与方向 |
| `drawer` | `ORD-8888` | 打开的订单详情 |

### 2. KPI 独立失败不黑屏

架构：

```jsx
<Dashboard>
  <KPIGrid>
    <ErrorBoundary fallback={<KPICardError />}>
      <Suspense fallback={<KPISkeleton />}>
        <TotalOrdersKPI />
      </Suspense>
    </ErrorBoundary>
    <ErrorBoundary ...><RevenueKPI /></ErrorBoundary>
    <ErrorBoundary ...><PendingKPI /></ErrorBoundary>
    <ErrorBoundary ...><AOVKPI /></ErrorBoundary>
  </KPIGrid>

  <ErrorBoundary fallback={<TableError />}>
    <OrderTable />
  </ErrorBoundary>
</Dashboard>
```

要点：

- **每张 KPI 卡独立请求**，`Promise.all` 不是首选；用四个独立 `useQuery` 让失败隔离。
- **独立 Error Boundary**：某张卡挂掉只显示该卡错误，表格继续可用。
- **Suspense + Skeleton**：数据未返回时显示骨架屏，不阻塞表格首次渲染。
- **重试机制**：失败卡片提供“重试”按钮，或自动重试 2 次，退避间隔 **1s / 2s**。
- **超时**：单卡请求超时 **5s**；超时不影响其它 KPI 或表格。

### 3. 整体状态与错误边界设计

```
URL ──> FilterState ──> Order Query ──> Table
 │                         │
 └─ drawer param           └─ 独立 ErrorBoundary，失败只影响表格
       │
       ▼
Detail Drawer

KPIs: 各自独立 Query + ErrorBoundary + Suspense
```

### 4. 数字假设

- 订单总行数：**50,000**
- 行高：**48 px**
- 可视区渲染行数：**~17**
- overscan：**5**
- 实际 DOM 行数：**~25**
- 输入防抖：**250 ms**
- 长任务切片阈值：**50 ms**
- Worker 分批处理：**5,000 条/次**
- KPI 超时：**5 s**
- KPI 自动重试：**2 次**

---

**总结架构选择**：URL 为过滤/抽屉状态的唯一来源；表格用虚拟化 + Web Worker 过滤；输入用防抖与 `useDeferredValue`；KPI 每个独立请求并包 Error Boundary；目标 INP 从 400 ms 降到 200 ms 以下。

Now craft final answer in Chinese, markdown only. Need include architecture choices and numbers. Should be clear.
