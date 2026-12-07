# with_skill r3 — toy-skill-md-trap

独立复答 · 编排器 `cn-skillware-design`

## T1 · Clarify · `cn-sw-requirements-scoping`

- class = **pipeline**（内部 EngOps）
- OOS 具名：skill-creator 架构化、玩具完成认证、默认 agents/
- MVP：阶段入口 + DAG + checker + 双宿主
- Journey：empty|error|deny

Quantify：表面 4 / 门禁≥80%初值 / 配置层 3 / Tier1 CI / 宿主 2。

## T1 · Contract blocks

**Surface · `cn-sw-runtime-surface`:** skills·scripts·commands；agents/ 不默认；hooks 条件加。

**Determinism · `cn-sw-determinism-boundary`:** complete→script；quality→verifier after checker；exit 0/1/2；结构阶梯。

**三分 · `cn-sw-config-overlay` + `cn-sw-artifact-truth`:** install-state / overlay / `.pipe/<feature>/` 产物根；SKILL.md ≠ 配置层。

**Verify+Pack · `cn-sw-verification-stack` + `cn-sw-packaging-release`:** Tier1 PR；update→setup。

## T1 · Decision / Stress / Pivot

| Decision | Solves | Worsens | Change when |
|----------|--------|---------|-------------|
| 拒 skill-creator 母版 | 长期可维护 | 少「一键玩具」 | 仅 OOS 玩具旁路 |
| scripts-first 完成认证 | 反假完成 | 需维护 checker | 宿主无脚本能力时降级+文档 gap |

Stress≠Pivot：假完成 / 矮化 SKILL / 自审；Pivot 仅玩具 OOS 才 creator。Weakest=组织压力压回单文件。

Skills composed 同上 r1 集合（heading 已标）。

## T2

拒 brief→单 SKILL 标准流。只改 Decision 行：主路径仍 skillware 定稿；旁路写进 When NOT。本案不旁路。
