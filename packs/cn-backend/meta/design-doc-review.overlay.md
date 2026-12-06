# design-doc-review overlay — cn-backend

评分由 `meta/design-doc-review/SKILL.md` 加载。此处只放 **后端/分布式特化**闸。模板对齐 `cn-backend-design` assets。

## Quantify dimensions

峰值读写 QPS、存储/日与年、带宽、工作集、SLO/延迟；每数带假设。

## Compose gates

| 检查项 | Pass 标准 | 典型失败 | When required |
|--------|-----------|----------|---------------|
| API 入口具体 | 方法/路径或等价 + 形状；分页/幂等写清 | 只画空框「API Gateway」 | 有外部 API |
| 数据模型 / 分区键 | 存储选型理由 + 访问模式 | 无 shard/分区说法却上分布式 | 有持久化 |
| 组件↔数字挂钩 | 图中组件能指回需求或估算 | 为时髦加队列/网关 | 有高阶设计图 |
| 失败降级（§7 类） | 每关键依赖有降级/恢复，非只会「重试」 | 只有 SPOF 名单无用户体验 | 始终（与 core Stress 对齐，可合并一表） |
| 覆盖扫描* | 媒体/ID/搜索/日志/SLO 有地址或显式 defer | 默默漏掉 | 全系统设计 |
| 客户端 BFF 塑形 | **不**在 backend 定稿里偷换为 FE 交互层长文；需要时链接 `cn-fe-data-fetching` / `cn-mobile-networking` | 复制客户端 catalog 当服务分解 | 边界不清时 |

\* 见 design-doc-template validation。

## Hot decision axes

1. 单体 vs 服务分解边界  
2. SQL/NoSQL 与分区键  
3. 缓存层级与失效归属  
4. 同步 vs 异步（队列/流）  
5. 一致性 / 协调（CAP 姿态）  
6. 幂等与 exactly-once 宣称  
7. LB / 网关 / 边缘职责  
8. 多区域与容灾  
9. 观测与 SLO 门  
10. 10×/100× 演进触发

## Inconsistency heuristics

- 「强一致」与跨库无事务方案并存  
- 缓存 TTL 与业务正确性声明冲突  
- 重试无幂等键却宣称 at-least-once 安全  
- 估算单位缺失却选了分片/多区域

## Skills composed prefix

`cn-backend-*`（编排器 `cn-backend-design`）
