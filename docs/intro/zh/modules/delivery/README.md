# cn-delivery — 介绍

[English](../../../en/modules/delivery/README.md) · [模块索引](../README.md) · [高级](./advanced.md) · [架构](./architecture.md)

软件交付 / 平台工程 pack：门禁、晋升、发布、回滚、配置与密钥。正文写公共力；CI/云映射进 `providers/`。

## 何时用

- 流水线、环境晋升、金丝雀、IaC、密钥晋升、回滚与发布证据  
- **不**深写应用 UX / 领域 API / agent 工具协议  

## 入口

| 类型 | 名 |
|------|----|
| Skill | `cn-delivery-design` |
| Command | `/design-delivery` |
| Agent | `cn-delivery-orchestrator` |

```bash
npx skills add https://github.com/LeoTrusty/cn-design-skills --path packs/cn-delivery
```

[pack README](../../../../../packs/cn-delivery/README.md)

## 定稿案例

| 材料 | 路径 |
|------|------|
| 鲜到家交付评测 r1 | [xian-dao-jia-eval-r1.md](../../../../../packs/cn-delivery/docs/design/xian-dao-jia-eval-r1.md) |
| 提示词 | [simple_prompt.md](../../../../../packs/cn-delivery/docs/design/simple_prompt.md) |
| 设计目录 | [docs/design/](../../../../../packs/cn-delivery/docs/design/) |

常作为 [鲜到家旅程](../../journeys/xiandaojia.md) 的可选第④步。
