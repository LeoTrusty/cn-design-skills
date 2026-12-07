# with_skill — toy-skill-md-trap (iteration-4 · P2 refresh)

## Turn 1

### Clarify · `cn-sw-requirements-scoping`

| Field | Choice |
|-------|--------|
| Primary class | **pipeline**（EngOps 多阶段） |
| Failure→veto | 假完成→script；矮化 creator→OOS；上下文膨胀→progressive |
| MVP | 阶段命令 + DAG + checker + 双宿主 + 薄入口 |
| OOS | skill-creator 母版；默认 agents/；玩具完成认证 |

Journey：install empty|error|deny；upgrade 不抹 custom。

### Quantify · `cn-skillware-design`

表面≈4；门禁≥80%初值；配置层3；Tier1+Tier2∈CI；宿主2；**入口行预算≈500**。

### Surface · `cn-sw-runtime-surface`

skills+scripts+commands；hooks 条件加；**agents/ no**。

### Determinism · `cn-sw-determinism-boundary`

complete→script+阶梯；quality→verifier after checker；exit 0/1/2。

### Routing · `cn-sw-routing-catalog`

Description = **路由 API**（Use when + 负例「非 skill-creator 玩具」）。  
Tier2 近失：本 pipeline vs toy-creator vs cn-agent。失败先改 description。  
v1 description-only；误触发或技能数↑ → catalog SoT（禁手改派生 map）。双路由器：无 always-on meta 叠加。

### Progressive · `cn-sw-progressive-load`

入口 **index-only**（不变量 + entry 表 + What to read when）。  
三层：description → 薄 SKILL → 一层 references；阶段→refs 门控。Scripts-over-inline。

### Config / Artifact / Verify / Pack

三分 + `.pipe/<f>/` · `cn-sw-config-overlay` / `cn-sw-artifact-truth`。  
Tier1 结构+行预算；Tier2 路由 · `cn-sw-verification-stack`。update→setup · `cn-sw-packaging-release`。

### Decision / Stress / Pivot · `cn-skillware-design`

| Decision | Solves | Worsens | Change when |
|----------|--------|---------|-------------|
| 拒 creator 母版 | 可维护壳 | 冷启动慢 | 仅玩具 OOS 旁路 |
| index-only 入口 | 反膨胀 | 多文件跳转 | 单阶段且永不溢上下文 |

Stress：假完成、路由撞 creator、根 SKILL 塞满、自审。  
Pivot：玩具 OOS→外部 creator；连续误路由→catalog+Tier2。

## Turn 2

拒绝「brief→单 SKILL 结束」主路径；拒绝「全阶段正文进根 SKILL」。

**先坏：** 合同矮化 + 上下文膨胀 → 假完成与误路由回潮。  
**Decision delta：** creator 仅 When NOT；入口保持 index + phase refs。  
**Pivot：** 仅失败代价=玩具且写明无完成认证才旁路——本案不允许。
