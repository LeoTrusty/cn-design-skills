# cn-delivery-skills

软件交付 / 平台工程 pack。正文写**公共力**（门禁、晋升、发布、回滚、配置与密钥）；CI/云厂商映射进 `providers/`（脚手架阶段默认 `generic`）。

**状态：** `0.1.0` scaffold — 编排器与积木骨架已落；正文待 `cn-skill-distill` 加深。

## Install

```bash
npx skills add ./packs/cn-delivery
claude --plugin-dir ./packs/cn-delivery
```

## Entry

- Skill: `cn-delivery-design`
- Command: `/design-delivery`
- Agent: `cn-delivery-orchestrator`

## Building blocks

| Skill | Role |
|-------|------|
| `cn-delivery-design` | Orchestrator |
| `cn-delivery-requirements-scoping` | Method |
| `cn-delivery-dora-budget` | Method / DORA + change budgets |
| `cn-delivery-env-promotion` | Component |
| `cn-delivery-ci-gates` | Component |
| `cn-delivery-release-strategy` | Component |
| `cn-delivery-iac` | Component |
| `cn-delivery-secrets-config` | Component |
| `cn-delivery-rollback` | Component |
| `cn-delivery-observability` | Component（发布证据；应用 RUM 链 FE/BE） |
| `cn-delivery-progressive-delivery` | Component（流水线级渐进 / kill；应用内 flag 链 FE/Mobile） |
| `cn-delivery-scaling-evolution` | Method |
| `cn-delivery-architecture-diagram` | Render |

## Ownership 边界

- **不**深写应用 UX / 领域 API / agent 工具协议（归对应 pack）。
- 应用内 feature flag 产品语义 → `cn-fe-feature-flags` / `cn-mobile-feature-flags`；本 pack 管 **发布面渐进与运维 kill**。
- 服务容量/存储 → `cn-backend-*`；本 pack 管 **如何把变更安全推到环境**。
