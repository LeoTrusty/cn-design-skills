# cn-delivery — 架构图

[English](../../../en/modules/delivery/architecture.md) · [介绍](./README.md) · [高级](./advanced.md)

```mermaid
flowchart TB
  O[cn-delivery-design]
  O --> Sc[requirements-scoping / dora-budget]
  O --> E[env-promotion]
  O --> G[ci-gates]
  O --> R[release-strategy / progressive-delivery]
  O --> I[iac / secrets-config]
  O --> Rb[rollback]
  O --> Ob[observability 发布证据]
  O --> A[architecture-diagram]
```

```mermaid
flowchart LR
  App[应用定稿<br/>FE/BE/Mobile/Agent] --> DL[cn-delivery-design]
  DL --> Env[dev → staging → prod]
```

案例：[xian-dao-jia-eval-r1.md](../../../../../packs/cn-delivery/docs/design/xian-dao-jia-eval-r1.md)
