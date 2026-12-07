# cn-skillware — 架构图

[English](../../../en/modules/skillware/architecture.md) · [介绍](./README.md) · [高级](./advanced.md)

## 产品壳积木

```mermaid
flowchart TB
  O[cn-skillware-design]
  O --> Req[requirements-scoping / scaling-evolution]
  O --> Sur[runtime-surface]
  O --> Det[determinism-boundary]
  O --> Or[orchestration / routing-catalog]
  O --> Art[artifact-truth / config-overlay]
  O --> Prog[progressive-load]
  O --> Auth[authority-review]
  O --> Ver[verification-stack]
  O --> Pkg[packaging-release / host-adapter]
  O --> A[architecture-diagram]
```

## 与 Agent / AI-dev 的位置

```mermaid
flowchart LR
  SW[cn-skillware<br/>可安装产品壳] -.-> AG[cn-agent<br/>应用内协议]
  SW -.-> AID[cn-ai-dev<br/>改代码工作流]
  SW --> Simple[simples/ashare-research<br/>落地样例]
```

定稿图：invoke `cn-sw-architecture-diagram`；工作定稿见 [docs/design/](../../../../packs/cn-skillware/docs/design/)。
