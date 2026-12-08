# cn-frontend — 高级用法

[English](../../../en/modules/frontend/advanced.md) · [介绍](./README.md) · [架构](./architecture.md)

## 与其他 pack 组合

| 对方 | 怎么组合 |
|------|----------|
| `cn-product` | 消费 handoff；禁止默默发明 MVP |
| `cn-backend` | API 契约 / 一致性链 `cn-backend-api-design`；BFF **塑形**仍归 `cn-fe-data-fetching` |
| `cn-mobile` | 共享原则镜像（client/server state、perf…）；端侧差异归 mobile |
| `cn-delivery` | 发布/金丝雀归 delivery；应用内 flag 语义归 `cn-fe-feature-flags` |

## 定稿硬闸（验收）

对照 [鲜到家定稿](../../../../../packs/cn-frontend/docs/design/xiandaojia-consumer-shop.md)：

- Clarify：具名 out-of-scope、旅程空/错/拒  
- Quantify：LCP/INP 等带单位  
- **Catalog + Interaction map**（不能只写「用 Query」）  
- 关键交互 FSM（含超时 → reconciling）  
- Stress 与 Pivot **分节**；Weakest 钉已声明张力  

## 常见陷阱（摘自 GUIDE）

未澄清就铺组件树；无预算谈性能；把服务端真相塞进全局 store；三页 MVP 上微前端；把 Query 结果同步进 Zustand「方便全局读」。
