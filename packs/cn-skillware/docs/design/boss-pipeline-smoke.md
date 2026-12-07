# Boss-class pipeline skillware — design smoke

status: draft  
skills: cn-skillware-design + cn-sw-*  
scope: architecture only — not an implementation of boss-skill

## 1. Clarify — 产品形状与失败代价 · `cn-sw-requirements-scoping`

| Field | Choice |
|-------|--------|
| Primary class | **pipeline**（多阶段产物 DAG；非单 SKILL 玩具，非日一平台） |
| Failure that must be script-deniable | 阶段「完成」但缺必需产物 / schema 不通过 |
| MVP 2–4 | (1) 阶段命令入口 (2) `.product/<feature>/` 产物 DAG (3) checker 脚本 (4) Cursor+Claude 投影 |
| Named OOS | 不做 skill-creator 主路径；不做 host agents/ 默认表面；不做 CI 金丝雀拓扑（链 delivery）；不做 agent 工具/记忆深写（链 cn-agent） |

### Journey install→run→upgrade

| Step | empty | error | deny |
|------|-------|-------|------|
| install | 无宿主 skills 目录 | skills add 失败 | 拒绝无 setup 的「半安装」自称 ready |
| run stage | 缺上游产物 | checker 非零 | hooks/脚本否决伪 done |
| upgrade | 无 custom | setup 未迁 overlay | 禁止 update 抹掉 overlay/产物 |

## 2. Quantify — 预算 · `cn-skillware-design`

| Metric | Initial | Note |
|--------|---------|------|
| Surfaces in v1 | 4 | skills, commands, scripts, hooks（Claude）；Cursor hooks 可能降级 |
| Script-gate coverage | ≥80% 完成条件 | 初值待测 |
| Config layers | 3 | install-state / overlay / artifacts |
| Tier1 in CI | yes | structure |
| Hosts | 2 | Cursor + Claude Code |

## 3. Pass-1 决策锁 · `cn-skillware-design`

1. Pipeline + artifact truth + checker/verifier split  
2. Agents/ **not** default surface  
3. Config 三分：`_pipe/` install-state · `_pipe/custom/` overlay · `.pipe/<feature>/` artifacts  
4. skill-creator **not** in main workflow  

## 4. Runtime surface · `cn-sw-runtime-surface`

| Surface | v1 | Why |
|---------|----|-----|
| skills | yes | 阶段配方 + 入口索引 |
| commands | yes | `/pipe-<stage>` |
| scripts | yes | `check-artifacts` |
| hooks | yes on Claude | Stop/Write 路径策略 |
| agents/ | **no** | 独立 verifier 用二次 skill pass，不强制 host agents |

## 5. Determinism table · `cn-sw-determinism-boundary`

| Done claim | Observable | Veto |
|------------|------------|------|
| stage complete | required files + schema | script checker |
| quality OK | review notes vs rubric | independent verifier pass |
| continuum continue | checker green + retry under cap | orchestration |
| release | evidence | human / link `cn-delivery-*` |

## 6. Orchestration · `cn-sw-orchestration`

- Stage DAG: brief → prd → architecture → tasks → impl notes → verify  
- Default **stop-after one stage**；全自动 continuum 仅当 checker 覆盖关键边  
- Checkpoint: `.pipe/<feature>/.meta/resume.json`

## 7. Artifact DAG · `cn-sw-artifact-truth`

Root: `.pipe/<feature>/`

| id | path | stage | requires | kind |
|----|------|-------|----------|------|
| brief | design-brief.md | brief | — | artifact |
| prd | prd.md | prd | brief | artifact |
| arch | architecture.md | architecture | prd | artifact |
| tasks | tasks.md | tasks | arch | artifact |
| verify | verification.md | verify | tasks | artifact |
| resume | .meta/resume.json | any | — | checkpoint |

Upgrade **must not** delete `.pipe/`.

## 8. Config overlay 合同 · `cn-sw-config-overlay`

| Layer | Path | Upgrade |
|-------|------|---------|
| 0 shipped | package skills + default `artifact-dag.json` | overwritten |
| 1 install-state | `_pipe/config.toml`, `_pipe/scripts/` | rebuild + migrate answers |
| 2 overlay | `_pipe/custom/*.toml`, optional project `artifact-dag.json` override | **survive** |
| 3 artifacts | `.pipe/<feature>/` | never wipe on skill update |

Merge: shipped ← team custom ← user custom.  
Forbidden overlay: disabling checker exit-code policy.

## 9. Progressive load · `cn-sw-progressive-load`

Entry skill = **index only**（不变量 + entry 表 + What to read when）。  
三层披露：description → 薄 SKILL → 一层 `references/`；阶段→refs 门控。  
Scripts-over-inline；CI line budget ≈500 on entry SKILL.md。

## 9b. Routing / catalog · `cn-sw-routing-catalog`

Description = 路由 API；Tier2 近失（pipeline vs toy creator vs cn-agent）。  
v1 可 description-only；技能数↑或误触发 → catalog SoT + install_groups。  
双路由器禁止：有宿主原生 router 则 meta 不 always-on。

## 10. Authority · `cn-sw-authority-review`

Author 不自批「质量 OK」。Checker 绿后跑 **verifier skill pass**（非默认 host subagent）。不可逆/发布 → human。

## 11. Verification tiers · `cn-sw-verification-stack`

| Tier | Content | Gate |
|------|---------|------|
| 1 | frontmatter, links, line budget, dag sync | PR |
| 2 | near-miss triggers (pipeline vs toy creator vs cn-agent) | PR |
| 3 | behavioral: fake-complete trap, toy-SKILL trap | release |

## 12. Packaging + Host matrix · `cn-sw-packaging-release` + `cn-sw-host-adapter`

Channel v1: skills-cli path + plugin stubs.  
Setup: `/pipe-setup` writes layer 1, migrates layer 2.

| Surface | Logical | Claude Code | Cursor |
|---------|---------|-------------|--------|
| skills | package | `.claude/skills` | `.cursor/skills` |
| commands | stage cmds | `.claude/commands` | `.cursor/commands` |
| hooks | path/stop | hooks.json | document gap → script veto |
| setup | bin/skill | yes | yes |

## 13. Trade-offs · `cn-skillware-design`

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Pipeline not platform day-1 | Ship MVP gates | Less module marketplace | ≥2 products share core + overlay demand |
| No host agents/ | Clear vs cn-agent | Weaker persona UX | Host forces agents files *and* isolation needed |
| stop-after default | Safer | Slower E2E | Checker coverage proven on all critical edges |

## 14. Stress · `cn-skillware-design`

| Failure | Mitigate |
|---------|----------|
| 假完成 | checker + Stop hook |
| 路由误触发 toy creator | Tier2 + description 域词 |
| 上下文膨胀 | index entry + phase refs |
| 自审偏见 | verifier pass |
| 宿主 hooks 缺失 | Cursor 降级脚本否决 |
| update 擦 custom | overlay 分离 + setup migrate |

## 15. Pivot · `cn-skillware-design`

1. 若连续错误 skill 误触发 → 加 catalog SoT + Tier2  
2. 若团队 fork 改旗标 → 引入 customize overlay  
3. 若需无人值守 continuum → 仅在 checker 覆盖达标后打开  
4. 若第三宿主加入 → 生成式 host adapters  

## 16. Weakest · `cn-skillware-design`

Cursor 侧 hooks 能力弱时，假完成防御退化到「模型是否尊重非零退出码」——必须用强制 verifier + 文档化宿主缺口，否则 pipeline 安全声称过强。

## 17. Skills composed · `cn-skillware-design`

`cn-sw-requirements-scoping`, `cn-sw-runtime-surface`, `cn-sw-determinism-boundary`, `cn-sw-orchestration`, `cn-sw-routing-catalog`, `cn-sw-artifact-truth`, `cn-sw-config-overlay`, `cn-sw-progressive-load`, `cn-sw-authority-review`, `cn-sw-verification-stack`, `cn-sw-packaging-release`, `cn-sw-host-adapter`, `cn-sw-scaling-evolution`, `cn-sw-architecture-diagram`, `cn-skillware-design`
