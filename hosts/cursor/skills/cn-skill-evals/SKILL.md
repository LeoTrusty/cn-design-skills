---
name: cn-skill-evals
description: >
  Maintainer-only: after distill land, update/add pack meta/evals and run
  with-skill vs baseline scoring. Requires packs/<pack>. Explicit invocation only.
disable-model-invocation: true
---

# cn-skill-evals（Cursor 家族入口）

**立即读取并执行** 仓库根目录相对路径：

`meta/skill-evals/SKILL.md`

端到端走完该协议，不要自行缩短。

**硬闸：** 必须先锁定 `packs/` 下目标模块（`cn-frontend` / `cn-mobile` /
`cn-agent` / `cn-backend` / `cn-delivery` / `cn-product`）。用户未指定且当前
上下文无法唯一推断时，列出选项请用户选择后再继续。
