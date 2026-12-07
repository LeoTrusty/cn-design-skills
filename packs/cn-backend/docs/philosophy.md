# cn-backend 设计理念：数字与失败模式决定架构

> 后端 / 分布式定稿。不背网红架构图；公共力在积木里，云厂商放在 `references/providers/`。  
> 面试向长文见 [GUIDE.md](./GUIDE.md)、[study-path.md](./study-path.md)。本文件讲「高并发专家」在本 pack 里指什么。

---

## 1. 一句话

> 不要背架构，要学塑造架构的力。没有唯一正确解——成功取决于你把哪些假设写明。

一千用户能跑的设计，到一百万可能是另一套系统。每份架构都是 **假设**：约束没变就成立；约束变了就只重画受影响的那一块。

「高并发」若没有 QPS、读写比、对象大小和峰值系数，就还不是设计输入。

---

## 2. 专家级指什么

专家不是先报 Kafka、Redis、分库分表的名字，而是按这个环走，并且每一步都能被追问：

1. **澄清** — 功能、非功能、明确不做；先收成少数核心能力（`cn-backend-requirements-scoping`）  
2. **估算** — QPS、存储、带宽、读写比。数字决定设计，「流量很大」不决定（`cn-backend-back-of-the-envelope`）  
3. **高层草图** — 客户端、负载均衡、服务、存储、缓存、队列、CDN 和对外 API；深入之前先对齐  
4. **权衡** — 每个大选择：解决什么、恶化什么、什么信号下改。没有这三列，不许点工具名  
5. **压失败** — 假定每个部件都会坏：单点、降级、恢复（`cn-backend-resilience-failure`）  
6. **只深挖最脆的一块** — 「写放大 10 倍」「丢一个区域」只改受影响的局部  

估算是可行性检查，不是精度竞赛：大胆取整、标单位、写下假设。不会改变决策的数不要算。

数量级经验本身就是设计开关：约 1k QPS 和约 1M QPS 不是同一系统；10 GB 能进内存，10 TB 就要分布式存储。估算在前，选型在后。

---

## 3. 力怎么分层（用到才展开）

| 层 | 在问什么 | 积木 |
|----|----------|------|
| L0 框 | 范围与数量级 | requirements-scoping · back-of-the-envelope |
| L1 边缘 | 怎么被找到、怎么分流量、静态怎么出 | dns · load-balancing · content-delivery |
| L2 服务 | API 与边界 | api-design · service-decomposition |
| L3 状态 | 存哪、缓存、大对象、发号、计数、搜索 | data-storage · caching · blob · sequencer · sharded-counters · search |
| L4 异步 | 队列/流、投递保证、定时任务 | messaging-streaming · task-scheduling |
| L5 正确性 | 一致性、法定人数、协调 | consistency-coordination |
| L6 运行 | 坏了怎么办、怎么看见 | resilience · observability · distributed-logging |
| L7 增长 | 10× / 100× 时哪一块先重画 | scaling-evolution |

高并发场景里常见的力是：**读多写少是否该缓存、热 key、写尖峰是否该排队、分片与重平衡、副本与分区时的一致性、限流与熔断后的降级故事**。哪一个先上场，由估算和读写比决定，不由清单顺序决定。

---

## 4. 定稿里看什么

- 假设与不做项写在明处  
- 有单位的规模表（含峰值系数；推测标初值待测）  
- 每个主要框：Solves / Worsens / Change it when…  
- 失败模式表：坏的是哪一段、用户看见什么、怎么恢复  
- 演进：什么信号出现时只改哪一块  

云厂商差异是同一公共力的投影，不把 AWS 控制台步骤写成唯一架构。

---

## 5. 不在这里深写

| 需要 | 去 |
|------|----|
| 问题 / MVP / 拒做 | `cn-product-*`（本包消费 handoff，不发明产品范围） |
| 浏览器里的 BFF 塑形、交互缓存 key | `cn-fe-data-fetching` |
| App 弱网 / 离线 | `cn-mobile-*` |
| 工具协议、记忆、沙箱 | `cn-agent-*` |
| 流水线、金丝雀、IaC | `cn-delivery-*` |
| 人少介入地改代码 | `cn-ai-dev-*` |

---

## 6. 收束

**后端专家级 = 先把「高并发」换成可检验的数量级 × 用权衡而不是组件名做选择 × 假定部件会坏并写出降级 × 约束变了只重画该重画的部分。**
