# cn-mobile — 架构图

[English](../../../en/modules/mobile/architecture.md) · [介绍](./README.md) · [高级](./advanced.md)

```mermaid
flowchart TB
  O[cn-mobile-design]
  O --> Sc[requirements-scoping<br/>交付形态矩阵]
  O --> Mir[镜像 FE 原则积木<br/>state / screen / perf / networking…]
  O --> Deep[offline-sync / app-lifecycle / hybrid-webview]
  O --> A[architecture-diagram]
```

```mermaid
flowchart LR
  FE[cn-fe-* 深写公共力] -.->|镜像差异| MO[cn-mobile-*]
  MO --> BE[链接 cn-backend-*]
```

案例：[docs/design/](../../../../../packs/cn-mobile/docs/design/)
