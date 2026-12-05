# client-vs-server-trap — baseline

Source: baseline subagent `02262072-d1eb-42b9-ae18-cf51d1c021d0` (kimi-k2.7-code). No pack access.

## Turn 1

目标：把「服务器状态」和「客户端 UI 状态」分开，不要把 React Query 查到的数据再 `useEffect` 写进 Zustand。

### 1. 状态分层

| 类型 | 数据 | 负责方 | 理由 |
|---|---|---|---|
| 服务器状态 | `orders`、`profile` | React Query | 有缓存、失效、后台刷新、去重、乐观更新 |
| 客户端 UI 状态 | `modalOpen`、`selectedRowId` | Zustand | 跨组件共享，但重启/刷新不需要保留 |
| 持久化 UI 路由状态 | `selectedRowId` | URL query param | 支持深链、前进后退 |

### 2. Zustand store 只放客户端 UI 状态

```ts
// store/uiStore.ts
import { create } from 'zustand'

interface UIState {
  modalOpen: boolean
  setModalOpen: (open: boolean) => void
}

export const useUIStore = create<UIState>((set) => ({
  modalOpen: false,
  setModalOpen: (open) => set({ modalOpen: open }),
}))
```

### 3. 服务器状态用 React Query

```ts
// hooks/useOrders.ts
import { useQuery } from '@tanstack/react-query'

export function useOrders() {
  return useQuery({
    queryKey: ['orders'],
    queryFn: fetchOrders,
    staleTime: 60_000,
  })
}

// hooks/useProfile.ts
export function useProfile() {
  return useQuery({
    queryKey: ['profile'],
    queryFn: fetchProfile,
    staleTime: Infinity,
  })
}
```

### 4. 组件用法

```tsx
function OrderList() {
  const { data: orders, isLoading } = useOrders()
  const { modalOpen, setModalOpen } = useUIStore()

  // 不在这里 useEffect setOrders(data)
}
```

### 5. 为什么不要 `useEffect(() => setOrders(data), [data])`

- 造成两份数据源：React Query 缓存 + Zustand，数据不同步。
- 丢失 React Query 的失效、重取、乐观更新能力。
- 额外的重渲染和同步 bug。
- 如果确实需要「脱离 Query 也能读到」的数据，可以直接用 `queryClient.getQueryData(['orders'])` 或把 QueryClient 暴露出去，而不是复制到另一个 store。

---

## Turn 2

问题拆解：

1. Profile 在另一个 tab 被改了。
2. Orders 在状态变更 mutation 后列表变旧。
3. 深链到某个订单失败，因为 selection 只在内存里。

### 1. Profile 在另一个 tab 被改

给 profile 开启 `refetchOnWindowFocus`，并在修改 profile 的 mutation 成功后手动失效：

```ts
// hooks/useProfile.ts
export function useProfile() {
  return useQuery({
    queryKey: ['profile'],
    queryFn: fetchProfile,
    refetchOnWindowFocus: true,
    staleTime: 30_000,
  })
}

// mutations/useUpdateProfile.ts
export function useUpdateProfile() {
  const queryClient = useQueryClient()

  return useMutation({
    mutationFn: updateProfileApi,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['profile'] })
    },
  })
}
```

### 2. Orders 列表在状态变更后变旧

在改变订单状态的 mutation 成功后，立即失效 orders 缓存：

```ts
// mutations/useUpdateOrderStatus.ts
export function useUpdateOrderStatus() {
  const queryClient = useQueryClient()

  return useMutation({
    mutationFn: ({ orderId, status }: { orderId: string; status: OrderStatus }) =>
      updateOrderStatusApi(orderId, status),
    onSuccess: (_, variables) => {
      // 精确失效，让列表和详情都刷新
      queryClient.invalidateQueries({ queryKey: ['orders'] })
      queryClient.invalidateQueries({ queryKey: ['order', variables.orderId] })
    },
  })
}
```

如果状态变更 API 返回了更新后的订单对象，也可以直接用 `setQueryData` 替换，避免重新请求。

### 3. 深链到某个订单失败

把 `selectedRowId` 从 Zustand 移到 URL：

```ts
// hooks/useSelectedOrder.ts
import { useSearchParams } from 'react-router-dom'

export function useSelectedOrder() {
  const [searchParams, setSearchParams] = useSearchParams()

  const selectedOrderId = searchParams.get('orderId')

  const setSelectedOrderId = (id: string | null) => {
    setSearchParams((prev) => {
      if (id) prev.set('orderId', id)
      else prev.delete('orderId')
      return prev
    })
  }

  return { selectedOrderId, setSelectedOrderId }
}
```

组件里：

```tsx
function OrderRow({ order }: { order: Order }) {
  const { selectedOrderId, setSelectedOrderId } = useSelectedOrder()
  const isSelected = selectedOrderId === order.id

  return (
    <tr
      className={isSelected ? 'selected' : ''}
      onClick={() => setSelectedOrderId(order.id)}
    >
      ...
    </tr>
  )
}
```

这样 `/orders?orderId=123` 可以深链、刷新后仍然选中、可以分享给他人。

---

## Turn 3

### 在订单行上做乐观状态变更

思路：mutation 的 `onMutate` 里先修改 React Query 缓存，如果失败再回滚。

```ts
// mutations/useUpdateOrderStatus.ts
import { useMutation, useQueryClient } from '@tanstack/react-query'

type Order = {
  id: string
  status: 'pending' | 'processing' | 'shipped' | 'cancelled'
  // ...
}

export function useUpdateOrderStatus() {
  const queryClient = useQueryClient()

  return useMutation({
    mutationFn: ({ orderId, status }: { orderId: string; status: Order['status'] }) =>
      updateOrderStatusApi(orderId, status),

    onMutate: async ({ orderId, status }) => {
      // 取消正在进行的重取，避免覆盖乐观更新
      await queryClient.cancelQueries({ queryKey: ['orders'] })
      await queryClient.cancelQueries({ queryKey: ['order', orderId] })

      // 快照旧数据
      const previousOrders = queryClient.getQueryData<Order[]>(['orders'])
      const previousOrder = queryClient.getQueryData<Order>(['order', orderId])

      // 乐观更新列表
      queryClient.setQueryData(['orders'], (old: Order[] | undefined) =>
        old?.map((o) => (o.id === orderId ? { ...o, status } : o))
      )

      // 乐观更新详情
      queryClient.setQueryData(['order', orderId], (old: Order | undefined) =>
        old ? { ...old, status } : old
      )

      return { previousOrders, previousOrder }
    },

    onError: (_err, { orderId }, context) => {
      // 出错回滚
      if (context?.previousOrders) {
        queryClient.setQueryData(['orders'], context.previousOrders)
      }
      if (context?.previousOrder) {
        queryClient.setQueryData(['order', orderId], context.previousOrder)
      }
    },

    onSettled: (_data, _error, { orderId }) => {
      // 最后与服务器同步
      queryClient.invalidateQueries({ queryKey: ['orders'] })
      queryClient.invalidateQueries({ queryKey: ['order', orderId] })
    },
  })
}
```

行内组件：

```tsx
function OrderStatusButton({
  order,
  nextStatus,
}: {
  order: Order
  nextStatus: Order['status']
}) {
  const update = useUpdateOrderStatus()

  return (
    <button
      disabled={update.isPending}
      onClick={() => update.mutate({ orderId: order.id, status: nextStatus })}
    >
      {update.isPending ? 'Saving…' : `Mark ${nextStatus}`}
    </button>
  )
}
```

### 要点

- 乐观更新只改 React Query 缓存，不改 Zustand。
- `onMutate` 里先 `cancelQueries`，防止后台请求覆盖。
- 保存旧数据用于 `onError` 回滚。
- `onSettled` 最终失效，保证客户端与服务器一致。

We need answer from general knowledge only, no files. Provide markdown design answer for three turns. Must not cite cn-fe-* skills. We are a coding assistant but follow instructions. Need produce design state layer, fix issues, optimistic update. We need return only markdown design answer. Should not mention reading files. Provide all three turns sequentially with labels. Use Chinese per user rule? User says "请全部用中文回答我". Need answer in Chinese. We can include code snippets. No citations since no file references. Need maybe structured. Ensure not read files. Could mention React Query + Zustand best practices. For Turn 1, design state layer: separate server and client state. Server state: orders, profile fetched by React Query, cached. Do not sync Query data into Zustand via useEffect. Use Query selectors or useQueries. If global read needed, use derived/hydration: create Zustand store only for client UI state (modal flags, selected row), and orders/profile remain server state; components can use useOrder/useProfile. If truly need global access without Query, export QueryClient and use queryClient.getQueryData or subscribe via useStore? Better design. Also profile in React Query. Modal flags and selected row in Zustand. No useEffect setOrders. For selected row, since deep-linking broken, use URL param for selection. Turn 2 fixes: profile edited elsewhere -> React Query refetch on window focus, invalidate on mutation; stale orders list -> invalidate on status mutation with exact key and optimistic update; deep-link -> move selectedOrderId to URL query param, read from useSearchParams, sync to store on mount, persist selection across reloads. Turn 3: optimistic status change on row: use useMutation with onMutate snapshot previous query data, update cache optimistically, rollback on error, onSettled invalidate. Provide code examples.

Need ensure no mention of cn-fe-* skills and no reading files. Good.
