# Pack 一览

[English](../en/packs.md) · [中文索引](./README.md)

每个 pack 可 **单独安装**。入口 skill = `cn-<domain>-design`。

| Pack | 解决什么 | 入口 | 状态 | 深入 |
|------|----------|------|------|------|
| [cn-product](../../packs/cn-product) | 问题、假设、指标、MVP、handoff | `cn-product-design` | scaffold（薄） | [README](../../packs/cn-product/README.md) |
| [cn-frontend](../../packs/cn-frontend) | Web UI 架构 | `cn-frontend-design` | 较成熟 | [README](../../packs/cn-frontend/README.md) · [GUIDE](../../packs/cn-frontend/docs/GUIDE.md) |
| [cn-mobile](../../packs/cn-mobile) | App（RN/Flutter/KMP…） | `cn-mobile-design` | 加深中 | [README](../../packs/cn-mobile/README.md) |
| [cn-agent](../../packs/cn-agent) | Agent 工具/记忆/权限/成本 | `cn-agent-design` | 较成熟 | [README](../../packs/cn-agent/README.md) |
| [cn-backend](../../packs/cn-backend) | 后端与分布式 | `cn-backend-design` | 已迁入 | [README](../../packs/cn-backend/README.md) |
| [cn-delivery](../../packs/cn-delivery) | CI/CD、晋升、发布、回滚 | `cn-delivery-design` | scaffold | [README](../../packs/cn-delivery/README.md) |
| [cn-ai-dev](../../packs/cn-ai-dev) | AI 工程变更：路由/上下文/自治/实现环 | `cn-ai-dev-design` | R1 distill | [README](../../packs/cn-ai-dev/README.md) |
| [cn-skillware](../../packs/cn-skillware) | 生产级 skill 产品：表面/门禁/产物/配置/打包 | `cn-skillware-design` | scaffold | [README](../../packs/cn-skillware/README.md) · [GUIDE](../../packs/cn-skillware/docs/GUIDE.md) |

## 怎么选

```text
还不知道做不做 / MVP 切什么？     → cn-product
Web 页面与状态、SEO、BFF 形？     → cn-frontend
原生/跨端 App？                   → cn-mobile
工具型 Agent / MCP / 权限沙箱？   → cn-agent
库存、队列、分片、一致性？         → cn-backend
流水线、环境、金丝雀、IaC？       → cn-delivery
迭代/重构/调研/高自治改代码？     → cn-ai-dev
做可安装可配置的 skill/agent 产品？ → cn-skillware
```

## 命令

各 pack `commands/`：`/design-product` · `/design-frontend` · `/design-mobile` · `/design-backend` · `/design-delivery` · `/design-ai-dev` · `/design-skillware`。

## 安装示例

```bash
npx skills add https://github.com/LeoTrusty/cn-design-skills --path packs/cn-backend
```
