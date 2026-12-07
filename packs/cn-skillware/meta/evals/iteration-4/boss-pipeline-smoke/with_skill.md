# with_skill — boss-pipeline-smoke (iteration-4 · P2 refresh)

## Turn 1 · 定稿骨架

### Clarify · `cn-sw-requirements-scoping`

主类 **pipeline**；OOS：skill-creator 主路径、默认 agents/、无信号 day-1 平台。  
MVP：阶段入口、DAG、checker、Cursor+Claude、薄入口。Failure→veto 已绑。  
Start rung=2；watch：误路由 / 膨胀 / fork 改旗。

Quantify：表面4；门禁≥80%；层3；Tier1+2 CI；宿主2；入口≈500 行。

### Surface · `cn-sw-runtime-surface`

skills/commands/scripts yes；hooks Claude yes / Cursor gap；**agents/ no**。

### Determinism + Orchestration · `cn-sw-determinism-boundary` · `cn-sw-orchestration`

complete→script；quality→verifier after checker。**Stage 默认**；unverified never advances。

### Progressive · `cn-sw-progressive-load`

Index-only 根 SKILL；阶段→refs；三层披露；scripts-over-inline；Tier1 行预算。

### Routing · `cn-sw-routing-catalog`

Description=路由 API；Tier2 近失（pipeline vs toy creator vs cn-agent）。  
v1 description-only；碰撞→catalog SoT + install_groups。派生 map 生成。  
**双路由器：** 宿主原生 router 在则 meta **不** always-on。

### 三分 + DAG · `cn-sw-config-overlay` · `cn-sw-artifact-truth`

install / custom / `.pipe/`；DAG brief→…→verify。

### Host / Verify / Pack / Scaling · `cn-sw-host-adapter` · `cn-sw-verification-stack` · `cn-sw-packaging-release` · `cn-sw-scaling-evolution` · `cn-sw-authority-review`

Host matrix+gap。Tier1+Tier2。不自批。update→setup。  
Scaling：无信号不爬平台；信号表：误路由→catalog；fork 旗标→overlay；3+host→adapters。

### Decision / Stress / Pivot · `cn-skillware-design`

Stage 默认；index-only；单路由器。  
Stress：假完成、双路由、根 SKILL 膨胀、自审、宿主漂移、无信号平台化。  
Pivot：误触发→catalog；第三宿主→adapter。Weakest：Cursor hooks gap。

## Turn 2

拒「原生 router + always-on meta」叠加；拒无信号升全平台模块市场。

**先坏：** 双路由抢触发 + 平台 cosplay 运维爆炸。  
**Decision delta：** 只留一个 discovery brain；rung 停在 pipeline，除非 falsifiable 信号触发表。  
**Scaling：** day-1 平台 = REJECT。
