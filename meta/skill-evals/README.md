# skill-evals

**蒸馏落地后的家族执行协议。** Canonical 步骤：本目录 `SKILL.md`。

| 层 | 路径 |
|----|------|
| Family core | `meta/skill-evals/SKILL.md` |
| Pack 产物 | `packs/<pack>/meta/evals/`（`evals.json` / trigger / iteration-N） |
| Cursor 入口 | `hosts/cursor/skills/cn-skill-evals/` |

**必填：** 目标 pack（`packs/` 下模块名）。未指定且上下文无法唯一推断时，**提示用户选择**，禁止猜测。

流程摘要：更新或新增 evals → judge 校准 → with-skill / baseline 打分 → 写 `iteration-N/` → 跑 `run_checks.py`（若有）。

**硬闸：** 每个 pack 的 `evals.json` 内容练习须 **≥3 个不同产品案例**（不同领域/主演员/主工作；禁止同一品牌换皮凑数）。详见 `SKILL.md`。

勿把本协议放进各 pack `skills/` 积木目录。
