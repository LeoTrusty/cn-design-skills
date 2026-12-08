# cn-mobile — 高级用法

[English](../../../en/modules/mobile/advanced.md) · [介绍](./README.md) · [架构](./architecture.md)

## 与 frontend 镜像

重叠原则（client/remote 状态、屏幕组合、性能、预算、网络/BFF、可观测、安全、a11y、flags）与 `cn-fe-*` **镜像**：本包只写端侧差异，不复制长文。

## 本包深写

| Concern | Owner |
|---------|-------|
| Offline / conflict / outbox | `cn-mobile-offline-sync` |
| Process death / resume | `cn-mobile-app-lifecycle` |
| WebView / JSBridge / 离线包 | `cn-mobile-hybrid-webview` |

## 组合建议

- 同一产品 Web + App：先 `cn-product`，再并行 frontend / mobile；共享假设，分写定稿。  
- API / 一致性：链 `cn-backend-*`，客户端 facade 归 `cn-mobile-networking`。  
- 勿把 CMP 当成「三端差异消失」。

对照案例：[smoke-offline-notes.md](../../../../../packs/cn-mobile/docs/design/smoke-offline-notes.md)（离线冲突）、[smoke-consumer-feed.md](../../../../../packs/cn-mobile/docs/design/smoke-consumer-feed.md)（Feed 形态）。
