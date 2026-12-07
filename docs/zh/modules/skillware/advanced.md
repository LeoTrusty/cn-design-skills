# cn-skillware — 高级用法

[English](../../../en/modules/skillware/advanced.md) · [介绍](./README.md) · [架构](./architecture.md)

Pack 内更细的高级说明：[docs/guide/advanced.md](../../../../packs/cn-skillware/docs/guide/advanced.md)。

## 与其他 pack 组合

| 需求 | 归属 |
|------|------|
| Skill 产品壳（表面/门禁/产物/配置/打包） | `cn-sw-*` |
| Agent 应用内工具/记忆 | 链 `cn-agent-*`，不复制 |
| 用 agent 改业务代码 | 链 `cn-ai-dev-*` |
| CI/发布拓扑 | 链 `cn-delivery-*` |
| 定稿合同审阅 | `cn-design-doc-review` + skillware overlay |

## 关键门禁

- **脚本否决** vs LLM 判断：硬规则进脚本；模型只做 typed judgment。  
- Chat 不是 handoff；断点靠磁盘产物 + schema。  
- 安装态 / custom overlay **≠** 产物树。  
- 宿主矩阵诚实标 gap（如 Cursor hooks 弱于 Claude Stop hook）。

## 定稿 → 落地

1. 用 `cn-skillware-design` 出定稿（见 [from-design-to-mvp](../../../../packs/cn-skillware/docs/guide/from-design-to-mvp.md)）  
2. 对照 [a-share-individual-research.md](../../../../packs/cn-skillware/docs/design/a-share-individual-research.md)  
3. 参考 [simples/ashare-research](../../../../simples/ashare-research/) 装壳与配置分层  
