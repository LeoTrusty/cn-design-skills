# 维护者指南

[English](../en/maintainers.md) · [中文索引](./README.md)

## 日常 vs 维护

| 场景 | 用什么 |
|------|--------|
| 给产品做设计 | 各 `cn-*-design` |
| 设计生产级 skill/agent 产品壳 | `cn-skillware-design`（≠ `skill-creator`，≠ meta distill） |
| 审定稿有没有翻盘/缺章 | `cn-design-doc-review` + pack overlay |
| 加深/新增积木正文 | `cn-skill-distill`（显式调用） |

## 双语维护

见 [docs/README.md](../README.md) 约定：

- 用户文档：`docs/zh/*` ↔ `docs/en/*` 成对更新  
- 根：`README.md` ↔ `README.en.md`  
- `meta/` 合同：**中文单一权威**，英文只在 `docs/en/concepts.md` 做摘要，避免双合同  

## 新 pack checklist（摘要）

1. `packs/cn-<domain>/`：plugin、README、orchestrator、commands、agents  
2. `meta/design-doc-review.overlay.md`  
3. 接线：`meta/NAMING.md`、`OWNERSHIP.md`、`REASONING-LOOP.md` 量化行、根 README、`docs/zh|en/packs.md`  
4. 提示词样例：`docs/design/simple_prompt.md`  

## GitHub 发现度

仓库 About Description / Topics 建议见根 [README.md](../../README.md) 文末；标签需在 GitHub UI 配置。
