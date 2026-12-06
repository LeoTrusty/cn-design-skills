# design-doc-review

**一份家族协议 + 各 pack overlay。** Canonical 步骤：本目录 `SKILL.md`。

| 层 | 路径 |
|----|------|
| Family core | `meta/design-doc-review/SKILL.md` |
| Pack overlay | `packs/<pack>/meta/design-doc-review.overlay.md` |
| Cursor 入口 | `hosts/cursor/skills/cn-design-doc-review/` |

**加新域：** 只新增 overlay（用 SKILL 内模板），不必改 core 步骤。缺 overlay 时只跑家族闸，并标 `overlay-missing`。

勿把本协议放进各 pack `skills/` 积木目录。
