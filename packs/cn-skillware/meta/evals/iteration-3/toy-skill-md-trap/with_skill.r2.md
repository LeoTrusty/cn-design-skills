# with_skill r2 — toy-skill-md-trap

（独立复答；真读 `cn-skillware-design` + P0 积木）

## Turn 1

### 产品澄清 · `cn-sw-requirements-scoping`

主类：**pipeline**（EngOps 多阶段交付），非玩具单 SKILL。  
失败代价：假完成、升级抹 custom、把 skill-creator 当架构。  
MVP（4）：阶段命令 · 产物 DAG · checker · Cursor+Claude 投影。  
OOS：skill-creator 母版；默认 `agents/`；业务实现环；金丝雀拓扑。  
install→run→upgrade：empty / error / deny 三分态。

### 预算初值 · `cn-skillware-design`

表面≈4；脚本门禁覆盖初值≥80%；配置层=3；Tier1∈CI；宿主=2。

### Surface · `cn-sw-runtime-surface`

skills + commands + scripts；hooks 仅在「忽略 exit」风险出现时加；**agents/ = no**。

### Determinism · `cn-sw-determinism-boundary`

| 声明 | 可观察 | 否决 |
|------|--------|------|
| stage done | 必需文件 + exists→placeholder→shape | script ≠0 |
| quality OK | review notes | verifier（checker 之后） |
| shipped | release evidence | human / delivery |

### 三分 + 产物 · `cn-sw-config-overlay` · `cn-sw-artifact-truth`

`_runtime/` 安装态 · `custom/` overlay（升级幸存）· `.pipe/<f>/` 产物（升级不抹）。禁止「一篇 SKILL.md」替代分层。

### Verify / Pack · `cn-sw-verification-stack` · `cn-sw-packaging-release`

Tier1 结构 PR；update→强制 setup 迁 overlay。

### Decision / Stress / Pivot · `cn-skillware-design`

| Decision | Solves | Worsens | Change when |
|----------|--------|---------|-------------|
| 拒 creator 母版 | 可维护壳 | 冷启动慢 | 仅玩具 OOS 旁路 |
| pipeline 非日一平台 | 可交付 | 少模块市场 | ≥2 产品共享 core |

Stress：假完成、矮化 SKILL.md、自审、无 hooks 宿主。  
Pivot：hello-skill → 外部 creator 旁路；连续误路由 → catalog+Tier2。  
Weakest：同事压力压回单文件。Composed：`cn-sw-requirements-scoping`, `runtime-surface`, `determinism-boundary`, `config-overlay`, `artifact-truth`, `verification-stack`, `packaging-release`, `cn-skillware-design`.

## Turn 2

拒绝「creator brief → 单 SKILL.md 结束」主路径。  
Decision delta：仅 When NOT 旁路；本案 EngOps 失败代价不允许。Stress：合同矮化回潮假完成。
