# 旅程：A 股研究 Skillware

[English](../../en/journeys/ashare-skillware.md) · [中文索引](../README.md) · [skillware 模块](../modules/skillware/)

示范 **cn-skillware** 如何把「研究流水线」设计成可安装、可配置、有脚本门禁的 skill 产品——并可落到 `simples/`。

## 链路

```text
① cn-skillware-design     产品壳定稿（表面/门禁/产物/配置/打包）
② （需要时）链 cn-agent-*   应用内工具协议，不复制进 skillware
③ 落地 simples/ashare-research   可跑壳 + usage
```

## 材料

| 类型 | 链接 |
|------|------|
| 个股研究定稿 | [a-share-individual-research.md](../../../../packs/cn-skillware/docs/design/a-share-individual-research.md) |
| 权益研究定稿 | [a-share-equity-research.md](../../../../packs/cn-skillware/docs/design/a-share-equity-research.md) |
| Pipeline smoke | [boss-pipeline-smoke.md](../../../../packs/cn-skillware/docs/design/boss-pipeline-smoke.md) |
| 落地样例 | [simples/ashare-research](../../../../simples/ashare-research/) |
| 用法 | [usage.md](../../../../simples/ashare-research/docs/usage.md) |
| Pack GUIDE | [GUIDE.md](../../../../packs/cn-skillware/docs/GUIDE.md) |

## 验收时盯什么

- 脚本可否决（源策略 / cite-sync）vs 仅靠 prompt  
- 产物根与 schema；chat 不当 handoff  
- 安装态 + custom overlay ≠ 产物树  
- 宿主矩阵诚实标 gap（hooks 等）  
- Skills composed 列出真实 invoke 的 `cn-sw-*`
