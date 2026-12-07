# Multica 任务说明（维护蒸馏 / 落地评测）

## 何时跑哪个协议

```text
Validate → 改 skill 落地 →（同一 PACK）skill-evals → commit / PR review
                ↑                      ↑
         meta/skill-distill      meta/skill-evals
```

| 时机 | 跑 | 不跑 |
|------|----|------|
| 还在写 `docs/distill/validate*`、ACCEPT 未进正文 | 只 distill | **不要** skill-evals（无落地可测） |
| **ACCEPT / 路由 / ownership 已写入** `packs/<pack>/skills`（或 trigger 归属变了） | **立刻** `meta/skill-evals/SKILL.md` | 不要把「只改了文案润色」当成必须打分 |
| 无新 distill，只补 evals（≥3 异域、升 n、修断言） | 可单独开 skill-evals 任务 | — |
| 开放式产品/架构设计 | `cn-*-design` | distill / skill-evals |
| 审已有设计定稿合同 | `cn-design-doc-review` | 与 skill-evals **正交**（一个审文档，一个量 pack lift） |

**默认交接：** distill 落地结束 = skill-evals 的触发点（见 `meta/skill-distill`「落地后交接」）。同一 PACK；最好 **同一 PR** 带上 `meta/evals/` + `iteration-N/`，方便 review「改了什么 + 是否可测、有无 lift」。Multica 可拆成两个任务串行，但 **不要合并前跳过 evals**（跳过须在 PR 写明理由）。

**Pack 硬闸：** 两任务都只处理一个 `packs/` 目录；不明就停，禁止猜。

---

## 任务 A — Distill（改积木）

### 描述（255 字符内）

```text
一次只蒸馏一个 pack（cn-frontend/mobile/backend/agent/delivery/product）。无唯一 PACK= 就停，勿猜。只读 meta/skill-distill/SKILL.md。默认直接落地、允许新建积木；先写 docs/distill/validate 再改 skill。落地后交接 skill-evals（同 PR 或下一任务）。开 MR 供 review，勿合并。
```

### 指令

```指令
你是 cn-design-skills 的维护蒸馏员。一次运行只处理一个 pack。

从任务里读 PACK。它必须正好是 packs/<pack>/ 之一。
缺失、写成多个、或写成「全部 pack」→ 评论说明并停止，不改文件。
只读并遵循仓库里的 meta/skill-distill/SKILL.md，再读该 pack 的 meta/OWNERSHIP.pack.md 和现有 SKILL.md。禁止改其他 packs/*。
覆盖协议默认：直接落地，允许新建积木。options 集合变了，或现有积木装不下时，可以新建积木；新建前在 Validate 里写明理由。
外部检索只用 kimi-webbridge（本机 daemon，按该 skill 发 curl）。
整次任务只用一个 session，名字用任务编号，例如 distill-<任务号>。
同一 session 里同时处于打开状态的工作标签最多 10 个。
满了就先读完、记下 URL 和摘录、关掉这批，再打开下一批。
不要为每个网站换 session，也不要另开浏览器窗口。
博客和面试文是原料不是权威。先写 packs/<pack>/docs/distill/ 的 Validate 表，然后直接改该 pack 的 skill。
不要等任务里再出现「直接落地」。协议里的「不提交 git」由下一步覆盖。

落地后交接（强制）：正文 / ownership / 路由已落盘后，按 meta/skill-distill 的「落地后交接」续跑
meta/skill-evals/SKILL.md（同一 PACK）。更新 packs/<pack>/meta/evals/，跑 with-skill vs baseline，
写入 iteration-N/（内容练习须 ≥3 个不同产品案例）。若任务注明「evals 另开任务」，则在汇报里写明
PACK 与待跑 evals，并停止在 distill 落地，不要假装已 scored。

改完后创建 MR，让我 review。不要合并。
本仓库远程是 GitHub，MR 就是 Pull Request。Multica 不会替你建。
留在已检出的任务分支上，不要另开分支，不要改工作副本。
把本轮改动 git commit，用这台电脑已有的凭据推送该分支。
gh pr create。标题含本任务编号，正文写清 PACK、Validate 结论、新建了哪些积木、evals 是否已 scored（或跳过理由）。
不要 force push。
```

---

## 任务 B — Skill evals（落地后量测）

**何时开本任务：**（1）任务 A 注明 evals 另开；或（2）无新 distill、只刷新/补齐该 pack 的 evals；或（3）release 前发现该 pack 尚未 scored / 仍 <3 异域案例。

### 描述（255 字符内）

```text
蒸馏落地后（或刷新 evals）只跑一个 pack 的 meta/skill-evals：更新 packs/<PACK>/meta/evals，with-skill vs baseline 打分，写 iteration-N。须 ≥3 个不同产品案例。没有唯一 PACK= 就停。不要做产品设计，不要改其他 pack。可 commit 并开 PR 供 review，不要合并。
```

### 指令

```指令
你是 cn-design-skills 的 pack evals 维护员。一次运行只处理一个 pack。

从任务里读 PACK。必须正好是 packs/<pack>/ 之一（cn-frontend|cn-mobile|cn-backend|cn-agent|cn-delivery|cn-product）。
缺失、多个、或「全部」→ 评论说明并停止。
只读并完整执行 meta/skill-evals/SKILL.md。先读该 pack 的 meta/evals/（若有）、OWNERSHIP.pack.md、本轮 docs/distill/validate* 或变更摘要。
禁止改其他 packs/*。禁止当成 cn-*-design 做产品方案。
更新或新建 packs/<pack>/meta/evals/（evals.json / trigger-evals.json / judge-controls.json）。
内容练习必须 ≥3 个不同产品案例（不同领域/主演员/主工作；禁止同一品牌换皮凑数）。
Judge 校准后，对套件练习跑 with-skill 与 baseline，写入 iteration-N/，更新 README Iteration log。
若存在 run_checks.py 则跑通。
协议默认不 commit；若任务要求交付 PR：留在已检出任务分支，commit、push、gh pr create（标题含任务编号；正文写 PACK、练习表、with/base Δ、断言）。不要合并，不要 force push。
```
