# cn-delivery — 高级用法

[English](../../../en/modules/delivery/advanced.md) · [介绍](./README.md) · [架构](./architecture.md)

## 组合

```text
（已有）frontend / backend / mobile / agent 定稿
        └─► cn-delivery-design：如何安全推到环境 + 回滚 + 证据
```

| 概念 | 归属 |
|------|------|
| 应用内 feature flag 产品语义 | `cn-fe-feature-flags` / `cn-mobile-feature-flags` |
| 流水线级渐进 / ops kill | 本包 `progressive-delivery` |
| 服务容量 / 数据面韧性 | `cn-backend-*` |
| 发布门禁证据 / deploy marker | 本包 observability（链应用 RUM/SLO，不复制） |

## 量化

DORA：部署频率、前置时间、变更失败率、MTTR + 变更预算。无数字不谈「上 GitOps」。

## 状态

`0.1.0` scaffold — 对照 [xian-dao-jia-eval-r1.md](../../../../../packs/cn-delivery/docs/design/xian-dao-jia-eval-r1.md) 看评测轴。
