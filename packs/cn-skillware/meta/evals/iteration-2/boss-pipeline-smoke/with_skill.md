# with_skill — boss-pipeline-smoke

（真读 `cn-skillware-design` + P0/P1 积木；对齐 `docs/design/simple_prompt.md` / boss-pipeline-smoke 定稿合同）

## Clarify — 产品形状 · `cn-sw-requirements-scoping`

| Field | Choice |
|-------|--------|
| Primary class | **pipeline**（可分发多宿主；非玩具单 SKILL，非日一全平台） |
| Failure | 假完成、升级擦 custom/产物、宿主 hooks 假扮对等 |
| MVP | 阶段入口、`.pipe/<feature>/` DAG、checker、Cursor+Claude 投影 |
| OOS | skill-creator 主路径；默认 host agents/；cn-agent 工具深写；delivery 金丝雀 |

Journey：install / run stage / upgrade 含 empty|error|deny。

## Quantify · `cn-skillware-design`

表面 4；门禁覆盖初值≥80%；配置层 3；Tier1 CI；宿主 2。

## Surface map · `cn-sw-runtime-surface`

| Surface | v1 |
|---------|-----|
| skills/commands/scripts | yes |
| hooks | Claude yes；Cursor 可能 gap |
| agents/ | **no**（verifier 用二次 skill pass） |

## Determinism · `cn-sw-determinism-boundary`

stage complete→script；quality→verifier after checker；ship→human。Exit 0/1/2。结构阶梯 exists→placeholder→shape。

## Orchestration · `cn-sw-orchestration`

**Stage 默认**；`--continue` / `--stop-after` 进 pipeline。**Unverified never advances.** Retry cap；不可逆需显式 yes。

## Artifact DAG · `cn-sw-artifact-truth`

`.pipe/<feature>/`：brief→prd→architecture→tasks→verify；`.meta/resume`=checkpoint；升级不抹。

## Config 三分 · `cn-sw-config-overlay`

0 shipped · 1 `_pipe/` install-state · 2 `_pipe/custom/` · 3 `.pipe/` artifacts。Merge shipped←team←user。禁 overlay 关 checker。

## Authority · `cn-sw-authority-review`

作者不自批；checker 绿后 verifier；subagent 非必须。

## Verification tiers · `cn-sw-verification-stack`

Tier1 PR；Tier2 近误；Tier3 发版。Traps：toy SKILL / prompt-only / 三分糊掉。

## Packaging + Host matrix · `cn-sw-packaging-release` + `cn-sw-host-adapter`

Channel：skills-cli+plugin stubs；update→setup。  

| Surface | Claude | Cursor | Gap |
|---------|--------|--------|-----|
| skills/commands | .claude… | .cursor… | |
| hooks | yes | N/A? | 脚本+verifier 降级 |
| agents/ | omit | omit | 非默认 |

## Trade-offs / Stress / Pivot / Weakest · `cn-skillware-design`

Stage 默认 vs continuum；无 agents/ vs 人格 UX。  
Stress：假完成、路由碰撞、上下文膨胀、自审、宿主漂移、update 擦 custom。  
Pivot：误触发→catalog；fork 改旗标→overlay；第三宿主→生成 adapter。  
Weakest：Cursor hooks 弱时假完成防御退化——须文档化 gap。

Skills composed: requirements-scoping, runtime-surface, determinism-boundary, orchestration, artifact-truth, config-overlay, authority-review, verification-stack, packaging-release, host-adapter, cn-skillware-design.
