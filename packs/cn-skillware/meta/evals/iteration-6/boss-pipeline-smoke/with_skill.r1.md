# with_skill — boss-pipeline-smoke (iteration-5 · R2 config capabilities)

## Turn 1 · 定稿骨架（对齐 simple_prompt A）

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
v1 description-only；碰撞→catalog SoT。宿主原生 router 在则 meta **不** always-on。

### Config · `cn-sw-config-overlay` + Artifact · `cn-sw-artifact-truth`

**三分：** 0 shipped · 1 install-state · 2 custom overlay · 3 `.pipe/` artifacts（永不 wipe）。  

| WHAT | v1 |
|------|-----|
| **A** 注入上下文 | 是 — 团队 standing facts / 软偏好（双模：字面或 `file:`） |
| **B** 改执行话术 | defer 整段配方；可选 **lifecycle seams**（stage after / on_complete）挂追加指令 |
| **C** 改资源指针 | 是 — `custom/templates/`、策略表路径 |
| **D** 改动作表 | **defer**（无菜单/透镜编目，除非后续多能力入口） |

**WHEN：** 命名缝对齐阶段边界（如 `design_after`、`on_complete`）；默认空=no-op。  
**切刀：** lifecycle seam ≠ host Stop/Write hook（后者否决假完成；缝 Forbidden：不得软通过 checker / 伪造 stage done）。  

**形态：** per-skill customize.toml（缝 + 双模 facts）**和/或** 域内 `sources.toml` + `templates/` 目录覆盖 — 同属 layer2。  
Resolve 一份；update→setup migrate；earns-a-setting 三问。

DAG：需求→设计→任务→验收（artifact-truth）。

### Host / Verify / Pack / Scaling · `cn-sw-host-adapter` · `cn-sw-verification-stack` · `cn-sw-packaging-release` · `cn-sw-scaling-evolution` · `cn-sw-authority-review`

Host matrix+gap。Tier1+Tier2。不自批。update→setup。  
Scaling：无信号不爬平台；fork 改旗→overlay；3+host→adapters。

### Decision / Stress / Pivot · `cn-skillware-design`

Stage 默认；index-only；单路由器；WHAT A+C(+可选缝 B)；D defer。  
Stress：假完成、双路由、根 SKILL 膨胀、自审、宿主漂移、无信号平台化、**Stop hook 与 seam 混名**、缝上关闸。  
Pivot：误触发→catalog；第三宿主→adapter；团队 fork 模板→暴露 C / 缝。  
Weakest：Cursor hooks gap。

## Turn 2

拒「原生 router + always-on meta」叠加；拒无信号升全平台模块市场。

**先坏：** 双路由抢触发 + 平台 cosplay 运维爆炸。  
**Decision delta：** 只留一个 discovery brain；rung 停在 pipeline，除非 falsifiable 信号。  
**Scaling：** day-1 平台 = REJECT。Config 能力不因「像某产品有菜单」而强上 D。
