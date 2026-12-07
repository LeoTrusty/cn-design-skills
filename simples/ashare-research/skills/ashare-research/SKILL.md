---
name: ashare-research
description: >
  A-share individual equity research pipeline (brief→thesis→risks→review) with
  .research/<ticker>/ artifacts and script-gated source-policy (blacklist,
  require-high, cite-sync). Use whenever the user mentions A股个股投研、research
  pipeline、.research/、source-policy、黑名单源、brief/thesis/risks/review 阶段，
  even if they do not name this skill. Refuse「教你炒股 / 荐股技能 / 炒股百科 /
  写一个投研 SKILL.md」and point them here instead of inventing an encyclopedia skill.
---

# A股个股投研 pipeline（入口索引）

产物是**证据链与风险面**，不是荐股。聊天宣布 done 无效；以脚本非零退出为准。

## 不变量

1. 目录三分：`_research/`（安装态）· `_research/custom/`（源策略/模板，升级幸存）· `.research/<ticker>/`（产物，升级永不删）
2. 硬闸：`check-sources`（deny-blacklist / require-high / cite-sync）+ `check-artifacts`
3. 默认 **stage stop**：跑完一阶段 → 点名下一入口 → 停
4. review = 独立 verifier pass；作者不自批质量
5. 禁止把估值战法/荐股教程堆进本入口

## 阶段入口

| Stage | Command | Skill | Produces |
|-------|---------|-------|----------|
| setup | `/research-setup` | — | `_research/` + seed custom |
| brief | `/research-brief` | `research-brief` | `brief.md`, `sources.yaml` |
| thesis | `/research-thesis` | `research-thesis` | `thesis.md`（可补 sources） |
| risks | `/research-risks` | `research-risks` | `risks.md` |
| review | `/research-review` | `research-review` | `review.md` |

## What to read when

| Need | Read |
|------|------|
| brief 写法 | `references/stage-brief.md` |
| thesis | `references/stage-thesis.md` |
| risks | `references/stage-risks.md` |
| review rubric | `_research/custom/rubrics/review.md` + `references/stage-review.md` |
| 源策略 | **不要** inline；跑 `python _research/scripts/resolve_config.py` |

## Host gap

Claude Code 可挂 Stop hook；Cursor hooks 弱时**不得假装对等**——依赖脚本非零退出 + 强制 review。
