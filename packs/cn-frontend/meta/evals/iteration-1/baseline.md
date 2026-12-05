# client-vs-server-trap — baseline

Source: baseline subagent (no cn-design-skills pack access). Model: kimi-k2.7-code.

## Turn 1：状态分层设计

核心原则：**不要把“服务端状态”和“客户端 UI 状态”塞进同一个 Zustand store**。所谓“单一数据源”应该是**按职责分层**，而不是物理上只有一个 store。

### 1. 状态分类

| 状态 | 来源 | 应该放在哪里 | 原因 |
| --- | --- | --- | --- |
| 用户 Profile | 服务端 | **TanStack Query / React Query**（或 SWR） | 可能被别的 Tab 修改，需要缓存、失效、重新拉取 |
| 订单列表 Orders | 服务端 | **TanStack Query / React Query** | 列表会在 mutation 后变陈旧，需要自动失效/乐观更新 |
| 弹窗开关 Modal flags | 客户端 | **Zustand UI slice** 或局部 React state | 纯 UI，生命周期短 |
| 表格选中行 Selected row | 客户端/URL | **URL query param**（推荐）或 Zustand | 需要支持深链共享，不能只在内存 |

### 2. 架构图

```
API / Server
   │
   ▼
TanStack Query Cache  ←── 服务端真相（Server State）
   │              │
   │              ▼
   │    useProfile() / useOrders()
   ▼
React Components
   │
   ├── URL search params ──► 选中行 / 弹窗是否打开（可深链）
   │
   └── Zustand UI store ──► 主题、侧栏折叠、toast 等纯 UI
```

### 3. 实现示例

服务端状态用 React Query（`queryKey: ['profile']` / `['orders', filters]`，profile `staleTime: 5 * 60 * 1000`）。客户端 Zustand 仅保留纯 UI。选中行放到 URL：`/orders?orderId=123`。

架构选择：React Query 处理缓存/去重/失效；Zustand 只放客户端真相；URL 承载需分享/刷新的状态；不要一个全局 store。

---

## Turn 2：修复三个实际问题

1. **Profile 跨 Tab：** BroadcastChannel + `invalidateQueries(['profile'])`；并依赖 `refetchOnWindowFocus`。
2. **订单列表陈旧：** mutation `onSuccess` 失效 `['orders']` 与 `['order', id]`；或 `setQueryData`。
3. **深链：** 选中行与弹窗状态落地 URL；可增强为 `/orders/:orderId`。

---

## Turn 3：乐观状态变更

`onMutate`：cancelQueries → 快照 → 乐观 `setQueriesData` / `setQueryData`。  
`onError`：回滚 + toast。  
`onSettled`：invalidate 对齐服务端。  
UI：`disabled={isPending}`。  
强调乐观更新只影响 React Query 缓存，不污染 Zustand。
