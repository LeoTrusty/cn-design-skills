---
name: cn-skill-evals
description: >
  Maintainer-only: after a distill land (or when refreshing pack evals), update
  or add packs/<pack>/meta/evals artifacts, then run with-skill vs baseline
  scoring and record iteration-N. Do NOT use for product design — that is
  cn-*-design. Explicit invocation only. Requires a target pack under packs/.
---

# Skill evals（蒸馏落地后执行）

蒸馏（或等价合同改动）**落地之后**跑本协议：先把可测断言写进 / 更新
`packs/<pack>/meta/evals/`，再执行 **with-skill vs baseline** 打分并落
`iteration-N/`。本 skill **不是** `cn-*-design`，也 **不是** `cn-skill-distill`
本身——distill 改积木；本 skill 量测落地是否可测、是否仍有 lift。

## 输入

| 旋钮 | 必填？ | 默认 / 规则 |
|------|--------|-------------|
| **Pack** | **是** | 见下方「锁定 pack」——**无 pack 不得开跑** |
| Distill 变更摘要 | 强烈建议 | 本轮 ACCEPT / EVAL-ONLY / 路由变更；可从刚结束的 distill 会话或 `docs/distill/validate*.md` / `meta/distill-rounds/` 推断 |
| Exercises | 否 | 默认：跑 `evals.json` 里**全部**内容练习；用户可收窄为子集，但见下方「≥3 产品案例」硬闸 |
| n_runs / 臂 | 否 | 默认 **n=1** 定向对（落地冒烟）；用户要正式方差时升到 **≥3** |
| 自动写文件 | 否 | **yes**（本协议就是要落 evals + iteration）；Git commit **no**，除非用户明确要求 |

### 内容练习：≥3 个不同产品案例（硬闸）

`evals.json#evals` 必须维持 **至少 3 条**内容练习，且是 **3 个不同产品案例**——区分维度是 **领域 / 主演员 / 主工作**，不是同一品牌换皮或同一题改标题。

| 算不同案例 | 不算（凑数） |
|------------|--------------|
| 例如：B2C 零售 · 本地预约/服务 · 内部工具或 B2B SaaS · 双边撮合 · agent 工作台 | 同一「鲜到家」再写两道变体；只改约束 turn、域名不变 |
| 各题 `leads_with` 可重叠，但题面情境必须让通才无法一份答案粘贴三次 | 复制粘贴改 id；「练习 A 的回归」冒充第二案 |

**规则：**

1. **新建** `meta/evals/` 或本轮把内容套件从 0/1 拉起来 → 脚手架就必须一次写满 **≥3** 不同产品案例（可先有题面 + 断言，再在同一次 iteration 打分）。
2. **刷新**已有套件 → 禁止把条数减到 3 以下；本轮只改断言/加题时，保留既有异域案例。
3. **本轮 scored**：落地冒烟默认对套件内 **全部 ≥3** 练习各跑 with-skill / baseline；用户显式「只复测 id=…」时可子集，但 README 须标明套件仍差哪些未测，且 **不得**把子集写成「套件已合规」。
4. 旧 pack 若仍只有 1 题（历史最小集）→ 下次碰该 pack 的 skill-evals **必须先补到 ≥3 异域案例**再宣称落地冒烟完成；单题 iteration 只算技术债，不算协议达标。

### 锁定 pack（硬闸）

目标必须是 `packs/` 下某一模块目录名，当前合法集合：

`cn-frontend` · `cn-mobile` · `cn-agent` · `cn-backend` · `cn-delivery` · `cn-product` · `cn-ai-dev` · `cn-skillware`

**解析顺序：**

1. 用户在本轮明确写出 pack（如「对 cn-delivery 跑落地 evals」）→ 用之。
2. 否则从**本会话硬上下文**推断：打开的 `packs/<pack>/…` 路径、刚完成的 distill 目标 pack、用户正在编辑的 `meta/evals/` / `docs/distill/`。
3. **若仍无法唯一确定 → 停止并提示用户选择**，列出上表合法 pack，**禁止猜、禁止默默选最近改过的仓库根**。

推断为多候选时同样提示选择，不要合并跑多个 pack。

## 先读

锁定 pack 后立即读：

1. `packs/<pack>/meta/evals/README.md`（若有）
2. `packs/<pack>/meta/evals/evals.json` · `trigger-evals.json` · `judge-controls.json`（缺则按本协议最小脚手架新建）
3. `packs/<pack>/meta/OWNERSHIP.pack.md`（trigger 近失 oracle）
4. 本轮 distill 落地 diff / Validate 表 / EVAL-ONLY 条目
5. 最近一次 `iteration-*/SUMMARY.md` + `verdict.json`（若有，作回归对照）
6. 家族：`meta/DESIGN-CONTRACT.md` Orchestrator 产出合同（评分时对照完备性，不另造 rubric）

Rubric **只**用该 pack `evals.json` 里已定义的 7 behaviors（/35）。禁止另起一套平行分表。

## 方法步骤

### 1. 盘点落地 → 决定「更新」还是「新增」

把本轮 claim 分成可测意图：

| 意图 | 落到哪 |
|------|--------|
| 改默认 / 配方 / 硬闸（ACCEPT 已进正文） | `evals.json`：**更新**既有练习 `assertions[]`，或 **新增**练习（尤其新块 / ceiling-breaker） |
| 只适合当负例、不进正文（EVAL-ONLY） | 优先进 `assertions` 或 trap 练习，不回写 skill 正文 |
| 路由 / 归属变了 | **更新或新增** `trigger-evals.json` 近失（`should_trigger` + `route_to`；oracle=`OWNERSHIP.pack.md`） |
| 强/弱分带语义变了 | 轻量更新 `judge-controls.json` signals / bands，保持 strong/weak **分带不重叠** |
| 无决策变化的文案润色 | **跳过**内容臂；可只跑 `run_checks.py` |

最小内容练习形状（对齐现有 pack）：

```json
{
  "id": "kebab-id",
  "title": "…",
  "leads_with": ["cn-<pack-prefix>-…"],
  "should_compose": ["cn-<pack-prefix>-…"],
  "turns": ["turn1…", "turn2 constraint…"],
  "assertions": ["fail→pass 句，钉住本轮落地的默认/禁令"]
}
```

- `turns[]` **多轮**：先答 turn1，再注入后续约束；禁止一次糊完所有 turns（否则 `pivot_on_constraint` 无效）。
- 断言写 **可判真伪** 的落地句，不写「设计要好」类虚词。
- 新练习要能打到本轮改过的积木（`leads_with` / `should_compose`）。
- 套件遵守「≥3 不同产品案例」；每题 `id` / `title` / turn1 题面须能一眼看出域不同。

若 pack 尚无 `meta/evals/`：按同族最小集脚手架创建
`evals.json`（含 rubric + **≥3 不同产品**练习）、`trigger-evals.json`、`judge-controls.json`、
`README.md`、可选 `run_checks.py`（可仿 `packs/cn-delivery/meta/evals/`，但练习数按本闸升到 ≥3）。

### 2. 写入 / 更新 evals 文件

默认写到：`packs/<pack>/meta/evals/`。

- 改完后更新该目录 `README.md` 的 Iteration log 预留行或「待 scored」说明。
- 若存在 `run_checks.py`：为新增的关键近失 / 断言关键词补上**可脚本化**的守卫（能钉死的不要只靠 LLM judge）。
- **不** git commit，除非用户要求。

### 3. Judge 校准（打分前）

对 `judge-controls.json` 的 strong / weak 两臂用**同一套** rubric 试判：

- strong 落在其 `expected_total_band`
- weak 落在其更低且**不相交**的 band
- 分不开 → **本轮 scored 作废**，先修 controls / 判准，再继续

### 4. 执行 with-skill / baseline

对每个选定 exercise：

| 臂 | 做法 | 产物 |
|----|------|------|
| **with-skill** | 加载该 pack 的 `cn-*-design` + 相关积木；按 `turns[]` 顺序作答；真实引用 skill（heading provenance / 配方），禁止只靠模型背诵 | `iteration-N/<id>/with_skill.md` |
| **baseline** | **不**加载本 pack skills；同一 `turns[]`；允许通才答案（工具名清单、缺 Stress/Pivot、composition 低分是预期） | `iteration-N/<id>/baseline.md` |

`N` = 该 pack `meta/evals/` 下已有 `iteration-*` 的最大编号 + 1；若用户指定复测某次，按其指示（默认新建，不覆盖已 scored 历史）。

评分：

1. 按 `evals.json#rubric.behaviors` 各 0–5，总分 /35。
2. 逐条勾 `assertions[]` → pass / partial / fail（with-skill 应对齐本轮落地；baseline 允许大面积 fail）。
3. 记录 `composition`：with-skill 须 `block_invocation_real: true`（真读了积木）；baseline 应为 false / 低分。
4. **通过标准（落地冒烟）：** `with_skill.total > baseline.total`，且本轮新增断言在 with-skill 上 **pass**（或明确记为已知缺口）。
5. n≥3 时：每臂记 `runs[]` / `mean` / `stddev`；delta 未超过合并噪声则标 `within noise`，勿当硬回归。

### 5. 落盘 iteration

写入（路径均相对 `packs/<pack>/meta/evals/`）：

- `iteration-N/<exercise-id>/with_skill.md`
- `iteration-N/<exercise-id>/baseline.md`
- `iteration-N/verdict.json` — 每练习两臂分数、断言明细、`delta`、`n_runs`、校准笔记
- `iteration-N/SUMMARY.md` — 分数表、差距归因、限制（n=1?）、Next

`verdict.json` 最小字段对齐现有 pack（例：`packs/cn-delivery/meta/evals/iteration-1/verdict.json`）：
`iteration` · `status` · `rubric` · `exercises.<id>.{with_skill,baseline,delta}` · `n_runs`。

更新 `README.md` Iteration log 一行。

### 6. 确定性检查

若存在：

```bash
python3 packs/<pack>/meta/evals/run_checks.py
```

失败则先修 JSON / 守卫 / 断言关键词，再宣告本轮完成。

### 7. 向用户汇报（默认输出）

```markdown
## Pack
`cn-…`（如何锁定的：用户指定 / 上下文推断）

## Evals 变更
- 更新：…
- 新增：…
- trigger：…

## Scored
| Exercise | Domain | with-skill | baseline | Δ | 断言 with |
|----------|--------|------------:|---------:|--:|----------|
| … | … | …/35 | …/35 | … | a/b |

套件：N 个不同产品案例（须 ≥3；若本轮只测子集，列出未测 id）。

## Verdict
pass（套件 ≥3 异域 + 本轮所测均 with>base 且落地断言站住） / fail（缺口列表） / void（judge 未校准） / debt（仍 <3 异域，不得报达标）

## 产物路径
`packs/<pack>/meta/evals/iteration-N/…`

## 建议下一步（默认不执行）
- 升 n≥3 方差 / 补 provider 映射 eval / 授权后再 commit
```

## 与兄弟协议

| 协议 | 关系 |
|------|------|
| `cn-skill-distill` | 上游：落地后应 **交接** 到本 skill；EVAL-ONLY claim 由本 skill 吃进 evals |
| `cn-design-doc-review` | 审设计定稿合同；本 skill 审 **pack 能力是否可测、是否有 lift** |
| `cn-*-design` | with-skill 臂调用的对象；本 skill 不替代设计会话 |
| pack `meta/evals/*` | 唯一评分与产物落点 |

## Dos and don'ts

**Do：** 先锁 pack；`evals.json` 维持 ≥3 不同产品案例；断言钉落地句；多轮 turns；校准后再 scored；产物进 `packs/<pack>/meta/evals/`。  
**Don't：** 用同一产品换皮凑满 3 题；pack 不明还开跑；用通才印象代替读 `evals.json` rubric；单 turn 糊完 pivot；无授权 commit；把项目正解写进家族 meta；把单题历史最小集报成协议达标。

## References

- `meta/skill-distill/SKILL.md`
- `meta/design-doc-review/SKILL.md`
- `meta/DESIGN-CONTRACT.md`
- `packs/cn-product/meta/evals/`（≥3 异域产品案例套件范例）
- `packs/cn-delivery/meta/evals/`（历史单题冒烟；下次刷新须补满 ≥3）
- `packs/cn-backend/meta/evals/README.md`（方差与 judge 原则长文）
