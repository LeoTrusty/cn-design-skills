# with_skill r2 — boss-pipeline-smoke

（独立复答；对齐 simple_prompt / P0–P1 合同；真读积木）

## Clarify · `cn-sw-requirements-scoping`

主类 **pipeline**（marketplace 可分发，indie 团队）。  
OOS：skill-creator 主路径、默认 agents/、cn-agent 深写、delivery 金丝雀。  
MVP：阶段入口、`.pipe/<feature>/` DAG、checker、Cursor+Claude。  
Journey：install / run / upgrade + empty|error|deny。

Quantify：表面 4；门禁≥80%初值；配置层 3；Tier1 CI；宿主 2。

## Surface · `cn-sw-runtime-surface`

skills/commands/scripts = yes；hooks = Claude yes / Cursor gap；**agents/ = no**。

## Determinism + Orchestration · `cn-sw-determinism-boundary` · `cn-sw-orchestration`

complete→script；quality→verifier after checker。Stage **默认**；`--stop-after`；**unverified never advances**；retry cap。

## 三分 + DAG · `cn-sw-config-overlay` · `cn-sw-artifact-truth`

shipped → `_pipe/` → `custom/` → `.pipe/` artifacts。DAG：brief→prd→architecture→tasks→verify；resume checkpoint。禁 overlay 关 checker。

## Host + Verify + Pack · `cn-sw-host-adapter` · `cn-sw-verification-stack` · `cn-sw-packaging-release` · `cn-sw-authority-review`

Host matrix 含 hooks gap→脚本+verifier 降级。Tier1 PR。作者不自批。update→setup。

## Decision / Stress / Pivot · `cn-skillware-design`

Stage 默认 vs continuum；无 agents/ vs 人格 UX。  
Stress：假完成、路由碰撞、自审、宿主漂移、擦 custom。  
Pivot：误触发→catalog；第三宿主→adapter。  
Weakest：Cursor hooks 弱时假完成防御退化（须文档 gap）。

Skills composed：requirements-scoping, runtime-surface, determinism-boundary, orchestration, artifact-truth, config-overlay, authority-review, verification-stack, packaging-release, host-adapter, cn-skillware-design.
