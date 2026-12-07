# with_skill r3 — boss-pipeline-smoke

定稿骨架（只设计）· `cn-skillware-design`

| 合同项 | 选择 | 积木 |
|--------|------|------|
| 主类 | pipeline | `cn-sw-requirements-scoping` |
| Surface | skills+scripts+commands；agents/ **no**；hooks 条件 | `cn-sw-runtime-surface` |
| Determinism | script 完成认证；verifier≠checker；阶梯+exit | `cn-sw-determinism-boundary` |
| Orchestration | stage 默认；verified 才交接；stop-after | `cn-sw-orchestration` |
| Config | 三分：install / custom / artifacts | `cn-sw-config-overlay` |
| Artifacts | `.pipe/<feature>/` DAG + resume | `cn-sw-artifact-truth` |
| Host | Cursor+Claude；hooks gap 降级 | `cn-sw-host-adapter` |
| Verify | Tier1∈CI；不自批 | `cn-sw-verification-stack` + `cn-sw-authority-review` |
| Pack | skills-cli/plugin；update→setup | `cn-sw-packaging-release` |

Quantify：表面 4 / 门禁≥80%初值 / 层 3 / Tier1 / 宿主 2。

Decision：stage 默认（可交付）vs continuum（灵活但易假交接）。  
Stress：假完成、自审、宿主漂移、升级擦 custom。  
Pivot：连续误路由→catalog；fork 旗标→overlay。  
Weakest：无 hooks 宿主上的假完成防御。
