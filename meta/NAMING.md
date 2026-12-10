# Naming

| 层级 | 约定 | 例 |
|------|------|-----|
| 家族根 | `cn-design-skills` | 本仓库 |
| 可安装插件 | `cn-<domain>-skills` | `cn-frontend-skills` / `cn-delivery-skills` / `cn-product-skills` / `cn-ai-dev-skills` / `cn-skillware-skills` |
| Orchestrator skill | `cn-<domain>-design` | `cn-frontend-design` / `cn-delivery-design` / `cn-product-design` / `cn-ai-dev-design` / `cn-skillware-design` |
| 积木 skill 目录/name | `cn-<abbr\|domain>-<block>` | `cn-fe-client-state` · `cn-delivery-ci-gates` · `cn-product-mvp-cut` · `cn-ai-dev-change-router` · `cn-sw-runtime-surface` |
| Agent 文件 | `cn-<domain>-orchestrator.md` | `agents/` 下 |
| Slash 命令 | 带域前缀 | `/design-frontend` · `/design-delivery` · `/design-product` · `/design-ai-dev` · `/design-skillware` |
| 家族维护 skill（meta） | `cn-<purpose>`；目录 `meta/<purpose>/` | `cn-skill-distill` · `cn-skill-evals` · `cn-design-doc-review` |
| Steward（`stewards/`） | `cn-<purpose>`；目录 `stewards/cn-<purpose>/` | `cn-tool-framing` · `cn-docs-protocol` · `cn-tech-explore` |

规则：

1. 目录名 = frontmatter `name` = 安装后全局 ID，**一律 `cn-` 开头**。
2. 跨 pack 只引用裸 skill 名（反引号），禁止相对路径依赖其他 pack。
3. description 触发词带域上下文，避免多包抢同一短词（如裸 "state" / "design"）。
4. 缩写约定：frontend=`fe`；skillware=`sw`；mobile / agent / backend / delivery / product / ai-dev 用全称域前缀（`cn-mobile-*` / `cn-agent-*` / `cn-backend-*` / `cn-delivery-*` / `cn-product-*` / `cn-ai-dev-*` / `cn-sw-*`）。
5. **勿混淆：** 家族维护协议 `cn-skill-distill` / `cn-skill-evals`（meta）≠ 域 pack `cn-skillware` / `cn-sw-*`（生产级 skill 产品工程）。
6. **Stewards ≠ packs：** `stewards/` 与 `packs/` 平级，可蒸馏、非可安装域插件。Policy 面（如 docs）与 Framing 面（如 tool-framing）都用 `cn-<purpose>`，**不要**叫 `cn-product-*` / `cn-*-design`（避免抢业务 framing 与域定稿触发词）。
