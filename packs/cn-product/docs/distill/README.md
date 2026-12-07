# cn-product distill notes

薄 pack。加深顺序建议：

1. `cn-product-problem-framing` + `cn-product-mvp-cut` + `cn-product-outcome-metrics`
2. `cn-product-hypothesis-register` + `cn-product-journey-priority`
3. `cn-product-handoff`（对 `cn-*-design` 的合同样例）
4. Smoke：同一提示词 framing → handoff → frontend design Clarify 不发明范围

入口：`meta/skill-distill` 或本 pack `.cursor/skills/cn-skill-distill`。

## r1（2026-12-07）— Landed

| 文件 | 内容 |
|------|------|
| `sources-en.md` / `sources-zh.md` | 原料索引 |
| `visited-urls.md` | 深读 URL |
| `claims-r1.jsonl` | 原子 claim |
| `validate.md` | ACCEPT/REJECT + **已落地**摘要 |

正文：9 个 `skills/*/SKILL.md` 已按 Validate 加深（无新积木 / 无 commit）。

## r2（2026-12-07）— Landed

| 文件 | 内容 |
|------|------|
| `claims-r2.jsonl` | 机会/证据阶梯/反人群/handoff 锁定 |
| `validate-r2.md` | ACCEPT/REJECT + 已落地 |

加深：机会≠方案、滩头与可观察反人群、沉默≠拒做、证据阶梯、产品结果海拔、开放问题 blocking。未强制完整机会方案树。未 commit。

## r3（2026-12-07）— Landed

| 文件 | 内容 |
|------|------|
| `validate-r3.md` | Gherkin 不成单独技能；新建 example-mapping |

新积木：`cn-product-example-mapping`。同时补 walking skeleton、四力、appetite、假门/礼宾/绿野仙踪。未 commit。

## r4 — Edgen PRD skills — Landed

`validate-r4-edgen-prd.md`。故事边界、路径级例子、不编造分叉、空态何时单列、比率分子分母、handoff 仍保留 OOS。未搬 PRD 模板。未 commit。

## r5 — Gherkin 内置（DISA-3）— Landed

`validate-r5-gherkin-builtin.md`。用户故事不够 → **新建** `cn-product-gherkin`（options 变了：Feature 从可选变 handoff 默认内置）。example-mapping 仍管发现；handoff/编排/ownership/overlay 已接。未搬 Edgen PRD 模板 / step defs。
