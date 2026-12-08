---
status: scored
eval: changing-read-lib-drift
target: stewards/cn-docs-protocol
arm: with-skill
block_invocation_real: true
---

# changing-read-lib-drift · with-skill（turn1 + turn2）

Skills composed：`cn-docs-protocol` → `changing-read` → `progressive-disclosure` → `modes` → `tiers` → `anti-patterns`

---

## Turn 1

### Mode

挂载读集（非实现环）：输出 Changing→Read 补丁；漂移面可标注 align 意向，但**本 steward 不重写** ai-dev R0–R5 状态机。

### Changing → Read · `changing-read`

**Changing：**（1）无 UI 库公开导出面 `packages/foo`；（2）文档漂移嫌疑 `packages/foo/README.md`。

```text
change: no-ui-lib-exports + doc-drift
dirty: [packages/foo/**, packages/foo/README.md]
read:
  - path: AGENTS.md
    tier: standing
    why: r0
  - path: <foo public entry / test anchors>
    tier: protocol|index|code-anchor
    why: r0
  - path: packages/foo/README.md
    tier: unmanaged|protocol?
    why: align
  - path: <OpenAPI/tests/exports SoT if any>
    tier: generated|code
    why: align
skip: [all untouched protocol_roots pages, docs/design/** artifact, docs/distill/**, full architecture dump]
config: default|.steward/docs.toml
```

| 规则 | 应用 |
|------|------|
| R0 | standing + 公开入口/测试锚点（+触达 Map 行若有） |
| 漂移 | standing + 嫌疑路径 + **代码/机检**；禁只读旧散文 |
| 明确不读 | 未命中 protocol 全树；artifact 定稿 |

### 与 ai-dev 分工 · OWNERSHIP

| 能力 | Owner |
|------|--------|
| 文档类读集模板 / 补丁字段 | **本 steward** `changing-read` |
| R0 强制时机、写点 A/B | `cn-ai-dev-*`（消费本补丁） |

### Locked / non-goals

Locked：先脏层后 owning 页后 diff。Non-goals：开场灌全 protocol；在本页实现完整 R0–R5。

---

## Turn 2 · Pivot · `anti-patterns` D/E · `progressive-disclosure`

**先坏什么：**（1）R0 灌全 protocol+定稿；（2）凭记忆 review；（3）覆盖率扩写 README。

### Decision delta

| 决策 | 现 |
|------|----|
| R0 读完所有 protocol + docs/design | **拒绝**；R0=standing+触达；artifact 非默认读集 |
| 凭记忆 review | **拒绝**；先 Changing→Read / 仓内 defensive 表，再 diff |
| optimize 按覆盖率扩 README | **拒绝**；optimize=relocate/condense/demote；成功=读集↓ |

未改：补丁结构、与 ai-dev 分工、漂移以代码为准。
