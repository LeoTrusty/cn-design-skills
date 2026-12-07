# cn-agent — 高级用法

[English](../../../en/modules/agent/advanced.md) · [介绍](./README.md) · [架构](./architecture.md)

## 与其他 pack 边界

| 需求 | 去哪 |
|------|------|
| Agent **应用内**工具/记忆/权限 | 本包 `cn-agent-*` |
| 生产级 **skill 产品壳**（门禁/产物/配置/打包） | `cn-skillware` / `cn-sw-*` |
| 用 agent **改业务代码** 的环 | `cn-ai-dev`（无 modules 专页） |
| Agent 控制台 UI | `cn-frontend` / `cn-mobile` |
| 评测进 CI / 发布 | `cn-delivery` |

## 高级提示

- 量化：延迟、并发、token/成本、成功率——无数字不谈「加记忆」。  
- `typed-judgment` vs 脚本否决：需要硬闸时考虑 Skillware `determinism-boundary`，不要用 prompt 假装可否决。  
- Server vs local：同一套积木，provider 映射不同；定稿写清部署面。
