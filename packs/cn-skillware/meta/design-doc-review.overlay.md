# design-doc-review overlay — cn-skillware

评分由 `meta/design-doc-review/SKILL.md` 加载。此处只放 **Skillware 产品工程** 特化闸；家族 Clarify/Stress/Pivot 等见 core。

## Quantify dimensions

对齐 `REASONING-LOOP` skillware 行 + 本 pack Answer contract：表面数量与种类、脚本门禁覆盖率、产物 schema 行数、配置层（安装态/覆盖/产物）是否拆清、Tier1–3 哪些进 CI、宿主矩阵规模。

## Compose gates

| 检查项 | Pass 标准 | 典型失败 | When required |
|--------|-----------|----------|---------------|
| Heading provenance | 标题含 owning `cn-sw-*` | 无 skill 标签 | 该 pack 定稿/回复 |
| 产品形状 | 单 skill / pipeline / 平台唯一主类；失败代价具名 | 未分类就开写 SKILL.md | 始终 |
| Surface map | 默认 skills+commands+hooks+scripts；agents 非默认必选 | 每案强塞 host agents/ | 始终 |
| Determinism table | 每条完成条件标明 script/hook vs LLM vs human 否决 | 「靠模型自觉」冒充完成 | 有流水线/门禁 |
| 配置三分 | `_install` / `custom overlay` / `artifact output` 拆清 | 把 `_bmad/**` 当一团 | 有目标工程落盘 |
| 产物真相源 | 路径 + schema/DAG + 升级不抹掉 | 聊天当进度；update 擦产物 | 有多阶段产物 |
| 验证分层 | Tier1/2/3 谁进 PR；假绿有 Stress 行 | 只有散文「要写 eval」 | 称可长期维护 |
| 不越界 | 无 skill-creator brief 主路径；不吞 cn-agent/ai-dev | 「先 design 再 creator」当标准流 | 始终 |

## Hot decision axes（delta 优先扫）

1. 产品主类（单/pipeline/平台）  
2. 是否需要 hooks / scripts 否决假完成  
3. 配置层路径与升级幸存  
4. 产物根与 overlay 是否同树混放  
5. Tier 哪层进 CI  
6. 宿主矩阵（单宿主 vs 多投影）  
7. 是否引入独立 verifier（非默认 agents）  
8. 残壳 settled：A 恢复 / B greenfield  

## Inconsistency heuristics

- 自称生产级却无脚本/hooks 否决「谎称完成」  
- `_bmad/` 与 `_bmad-output/`（或同类）混为一谈  
- 默认要求 host `agents/` 却无 authority 理由  
- 把 skill-creator handoff 写成编排器强制步骤  
- 称可维护却无 Tier1 结构校验  
- 用 cn-agent 工具协议或 cn-ai-dev 实现环冒充本域  

## Skills composed prefix

`cn-sw-*`（编排器记为 `cn-skillware-design`）
