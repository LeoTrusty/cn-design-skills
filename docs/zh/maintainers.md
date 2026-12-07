# 维护者指南

[English](../en/maintainers.md) · [中文索引](./README.md)

## 日常 vs 维护

| 场景 | 用什么 |
|------|--------|
| 给产品做设计 | 各 `cn-*-design`（见 [modules](./modules/README.md)） |
| 设计生产级 skill 产品壳 | `cn-skillware-design` |
| 审定稿翻盘/缺章 | `cn-design-doc-review` + pack overlay |
| 加深/新增积木 | `cn-skill-distill` → 默认交接 `cn-skill-evals` |

蒸馏任务模板 → [docs/multical.md](../multical.md)

## 双语维护

见 [docs/README.md](../README.md)：

- 用户文档：`docs/zh/*` ↔ `docs/en/*` 成对（含 `modules/`、`journeys/`）  
- 根：`README.md` ↔ `README.en.md`  
- `meta/`：**中文单一权威**  

## 新 pack / 新 modules 页

1. `packs/cn-<domain>/`：plugin、README、orchestrator、commands、agents、overlay  
2. 接线：`meta/NAMING.md`、`OWNERSHIP.md`、`REASONING-LOOP` 量化行、根 README、`docs/zh|en/packs.md`  
3. 若属「可组合设计域」且非 ai-dev：补 `docs/zh|en/modules/<name>/{README,advanced,architecture}.md`，并链 `docs/design/` 案例  
4. 提示词：`docs/design/simple_prompt.md`
