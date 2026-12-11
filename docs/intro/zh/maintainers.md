# 维护者指南

[English](../en/maintainers.md) · [中文索引](./README.md)

## 日常 vs 维护

| 场景 | 用什么 |
|------|--------|
| 给产品做设计 | 各 `cn-*-design`（见 [modules](./modules/README.md)） |
| 设计生产级 skill 产品壳 | `cn-skillware-design` |
| 审定稿翻盘/缺章 | `cn-design-doc-review` + pack overlay |
| 加深/新增积木（pack 或 steward） | `cn-skill-distill` → 默认交接 `cn-skill-evals` |
| 仓发布面（intro / README / MAP / `.steward`） | `cn-docs-protocol` |
| 认门 / 边界（非 pack） | [stewards.md](./stewards.md) · [modules/tool-framing](./modules/tool-framing/) · [modules/docs-protocol](./modules/docs-protocol/) · [modules/tech-explore](./modules/tech-explore/) · [`stewards/README.md`](../../../stewards/README.md) |

## 双语维护

见 [docs/README.md](../../README.md)：

- 用户文档：`docs/intro/zh/*` ↔ `docs/intro/en/*` 成对（含 `modules/`、`journeys/`）  
- 根：`README.md` ↔ `README.en.md`  
- `meta/`：**中文单一权威**  

## 新 pack / 新 modules 页

1. `packs/cn-<domain>/`：plugin、README、orchestrator、commands、agents、overlay  
2. 接线：`meta/NAMING.md`、`OWNERSHIP.md`、`REASONING-LOOP` 量化行、根 README、`docs/intro/zh|en/packs.md`  
3. 若属「可组合设计域」且非 ai-dev：默认在 pack `docs/` 建对外面（`GUIDE` / `scenarios` / `architecture`）；仓级 `docs/intro/*/modules/<name>/` **只留链接桩**，禁止双写长文  
4. 尚无 pack 对外面的旧域可暂留 intro modules 三件套，并链 pack `docs/design/` 案例  
5. 提示词：`docs/design/simple_prompt.md`
