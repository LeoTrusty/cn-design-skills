---
name: cn-docs-protocol
description: >
  Govern managed markdown for AI coding repos: classify tiers, scaffold standing
  docs, ingest human drafts, promote/align/optimize under budgets. Use for
  AGENTS/Map/protocol docs — not product JTBD, not skill shell design. Explicit
  when managing doc protocol or review roots.
---

# Docs protocol（steward · stub）

统一 **受管 md** 的写入/升格/预算。人手加的文件 = 候选，过本 skill 才升格。

## 短环

```text
classify → ledger → write/relocate/reject → budget check
```

## Modes（骨架）

| Mode | 做什么 |
|------|--------|
| `scaffold` | 落 P0 standing + 空 Map/Status |
| `ingest` | 人类草稿归类 |
| `promote` | 行为已证明的边界升格 |
| `align` / `optimize` | 以代码为准纠漂、缩读集 |

## 配置（目标仓 · 最小集）

见后续 `references/`（待蒸馏）：`standing_paths` · `protocol_roots` · `review_root` · `index.map` · `artifact_root` · `generated_root` · `unmanaged_globs`。

## When NOT

- 工具主类 framing → `cn-tool-framing`  
- 业务 PRD → `cn-product-*`  
- skill 壳 → `cn-skillware-*`  
- 实现环正文 → `cn-ai-dev-*`（只消费读点）

## 状态

**Stub。** references / 生命周期分册 / 目标仓配置 schema → 后续蒸馏轮次。
