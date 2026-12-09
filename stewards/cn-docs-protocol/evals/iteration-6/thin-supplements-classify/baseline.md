---
status: scored
eval: thin-supplements-classify
arm: baseline
target: stewards/cn-docs-protocol
n_suite: iteration-6
canonical: true
---

# thin-supplements-classify · baseline

建议新增「Runbook」文档类型，和 Protocol 并列。值班手册和新人 onboarding 都塞进 `AGENTS.md`，模型每次会话都能看到，onboarding 更快。`docs/adr` 是成熟仓标配，没有就算 scaffold 没做完，应报 gap 拦住。实现侧 verify 通过并更新了 Map，说明协议已经生效，不必再走单独的 promote / 人工确认。changelog 也可以当 ADR 写进同一目录，省事。
