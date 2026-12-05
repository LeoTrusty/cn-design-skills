# Ownership（跨 pack）

一事实一归属。其他 pack **链接**，不复制长文。

## 镜像规则（frontend ↔ mobile）

| 概念 | 深写归属 | 镜像方 |
|------|----------|--------|
| 客户端状态建模 / 单向数据流 | `cn-fe-client-state` | `cn-mobile-client-state`（补端侧差异） |
| 渲染/运行时性能原则与预算思维 | `cn-fe-rendering-perf` | `cn-mobile-runtime-perf`（补冷启/桥/包体积） |
| 错误与降级 UX | 各 pack 自有块 | 原则可互相 *pairs with*，细节不合并 |
| 离线同步 / 冲突 | `cn-mobile-offline-sync` | frontend 需要时链接 |

## Agent

工具协议、记忆/上下文、权限沙箱归 `cn-agent-*`。UI 只谈展示；分布式容量类问题可口头对齐 `system-design-skills`，**本仓库不依赖其路径**。

## Distill

Claim 先查本表与各 `meta/OWNERSHIP.pack.md`。跨包概念默认写入深写归属；镜像包只加平台触发与差异行。
