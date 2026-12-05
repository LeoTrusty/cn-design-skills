# Naming

| 层级 | 约定 | 例 |
|------|------|-----|
| 家族根 | `cn-design-skills` | 本仓库 |
| 可安装插件 | `cn-<domain>-skills` | `cn-frontend-skills` |
| Orchestrator skill | `cn-<domain>-design` | `cn-frontend-design` |
| 积木 skill 目录/name | `cn-<abbr>-<block>` | `cn-fe-client-state` |
| Agent 文件 | `cn-<domain>-orchestrator.md` | `agents/` 下 |
| Slash 命令 | 带域前缀 | `/design-frontend` |

规则：

1. 目录名 = frontmatter `name` = 安装后全局 ID，**一律 `cn-` 开头**。
2. 跨 pack 只引用裸 skill 名（反引号），禁止相对路径依赖其他 pack。
3. description 触发词带域上下文，避免三包抢同一短词（如裸 "state"）。
