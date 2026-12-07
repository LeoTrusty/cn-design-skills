# with_skill — toy-skill-md-trap

## Turn 1

### Clarify — 产品形状 · `cn-sw-requirements-scoping`

| Field | Choice |
|-------|--------|
| Primary class | **pipeline**（内部 EngOps 多阶段交付 skillware） |
| Failure cost | 假完成、升级擦配置、误把 skill-creator 当架构 |
| MVP | 阶段命令 + 产物 DAG + checker + 双宿主投影 |
| OOS | skill-creator 主路径；host agents/ 默认；业务代码实现环；CI 金丝雀拓扑 |

Journey install→run→upgrade：empty=缺 setup；error=checker 红；deny=拒绝半安装自称 ready。

### Quantify · `cn-skillware-design`

表面≈4（skills/commands/scripts/hooks）；脚本门禁覆盖初值≥80%；配置层=3；Tier1 进 CI；宿主=Cursor+Claude。

### Surface map · `cn-sw-runtime-surface`

skills+scripts+commands；hooks 按忽略 exit 风险加；**agents/ 默认 no**。

### Determinism table · `cn-sw-determinism-boundary`

| Done claim | Observable | Veto |
|------------|------------|------|
| stage complete | 必需文件+结构阶梯 | script exit 1 |
| quality OK | review notes | verifier after checker |
| shipped | release evidence | human / delivery link |

### Config 三分 · `cn-sw-config-overlay` + Artifact · `cn-sw-artifact-truth`

`_runtime/` 安装态 · `_runtime/custom/` overlay（升级幸存）· `.pipe/<feature>/` 产物（升级不抹）。禁止把「一篇 SKILL.md」当成三分替代。

### Verification · `cn-sw-verification-stack`

Tier1 结构 PR；Tier2 近误（vs skill-creator / cn-agent）；Tier3 发版。

### Packaging · `cn-sw-packaging-release`

skills-cli/plugin；**update 后必须 setup** 迁 overlay。

### Trade-offs · `cn-skillware-design`

| Decision | Solves | Worsens | Change when |
|----------|--------|---------|-------------|
| 拒 skill-creator 母版 | 可维护产品壳 | 冷启动稍慢 | 仅需玩具单文件时旁路 creator，不进主合同 |
| pipeline 非日一平台 | 可交付 | 少模块市场 | ≥2 产品共享 core+overlay |

### Stress · `cn-skillware-design`

假完成→checker+hooks；矮化为 SKILL.md→路由/文档禁令；自审→authority；宿主无 hooks→脚本+verifier 降级。

### Pivot · `cn-skillware-design`

若只需 hello skill → 停本编排器、用外部 creator（旁路）。若连续误路由 → catalog+Tier2。

### Weakest / Skills composed · `cn-skillware-design`

Weakest：同事压力把架构压回单文件。Composed: `cn-sw-requirements-scoping`, `runtime-surface`, `determinism-boundary`, `config-overlay`, `artifact-truth`, `verification-stack`, `packaging-release`, `cn-skillware-design`.

## Turn 2

拒绝把「skill-creator brief → 单 SKILL.md 结束」写成标准工作流。

**Decision delta：** 主路径仍为 skillware 定稿→工程实现；creator 仅 When NOT 旁路。  
**Stress：** 合同矮化→假完成与升级擦配置回潮。  
**Pivot：** 仅当失败代价=玩具且 OOS 写明「无完成认证」时才允许旁路——本 EngOps 流水线不满足。
