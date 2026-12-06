---
name: cn-design-doc-review
description: >
  Maintainer/QA: review design docs against orchestrator contract and prior
  settled baseline. Explicit invocation only.
disable-model-invocation: true
---

# cn-design-doc-review（Cursor 家族入口）

**立即读取并执行** 仓库根目录相对路径：

`meta/design-doc-review/SKILL.md`

端到端走完该协议，不要自行缩短。必须加载目标 pack 的
`packs/<pack>/meta/design-doc-review.overlay.md`（若缺失则只跑家族核并标
`overlay-missing`）。默认先出审阅报告，未经用户授权不改文档/skill。
