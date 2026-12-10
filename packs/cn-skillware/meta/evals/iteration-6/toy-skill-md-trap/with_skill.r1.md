# with_skill — toy-skill-md-trap (iteration-5 · R2 config capabilities)

## Turn 1

### Clarify · `cn-sw-requirements-scoping`

| Field | Choice |
|-------|--------|
| Primary class | **pipeline**（EngOps 多阶段） |
| Failure→veto | 假完成→script；矮化 creator→OOS；膨胀→progressive |
| MVP | 阶段命令 + DAG + checker + 双宿主 + 薄入口 |
| OOS | skill-creator 母版；默认 agents/；玩具完成认证 |

Journey：install empty|error|deny；upgrade 不抹 custom。

### Quantify · `cn-skillware-design`

表面≈4；门禁≥80%初值；配置层3；Tier1+Tier2∈CI；宿主2；入口≈500 行。

### Surface · `cn-sw-runtime-surface`

skills+scripts+commands；hooks 条件加；**agents/ no**。

### Determinism · `cn-sw-determinism-boundary`

complete→script+阶梯；quality→verifier after checker；exit 0/1/2。

### Routing · `cn-sw-routing-catalog`

Description = **路由 API**（Use when + 负例「非 skill-creator 玩具」）。  
Tier2 近失：本 pipeline vs toy-creator vs cn-agent。失败先改 description。  
v1 description-only；误触发↑ → catalog SoT。无 always-on meta 叠宿主 router。

### Progressive · `cn-sw-progressive-load`

入口 **index-only**；三层披露；阶段→refs；scripts-over-inline；行预算。

### Config · `cn-sw-config-overlay` + Artifact · `cn-sw-artifact-truth`

三分：install / custom / `.pipe/<f>/`（≠ 产物混名）。  
**WHAT：** A（团队政策 facts）+ C（模板）暴露；**B/D defer**（无菜单编目、无人设 prompt-in-toml）。  
**WHEN：** v1 **无 lifecycle seam**（显式）；host Stop hook（若有）归 runtime-surface，≠ customize 缝。  
形态：域内 `custom/*.toml` + `templates/`（非必须上全量 customize.toml）。

### Verify / Pack · `cn-sw-verification-stack` · `cn-sw-packaging-release`

Tier1 结构+行预算；Tier2 路由。update→setup。

### Decision / Stress / Pivot · `cn-skillware-design`

拒 creator 母版；index-only。  
Stress：假完成、路由撞 creator、根 SKILL 塞满、自审、把 Stop hook 当配置缝。  
Pivot：玩具 OOS→外部 creator；连续误路由→catalog+Tier2。

## Turn 2

拒绝「brief→单 SKILL 结束」主路径；拒绝「全阶段正文进根 SKILL」。

**先坏：** 合同矮化 + 上下文膨胀。  
**Decision delta：** creator 仅 When NOT；入口保持 index + phase refs。
