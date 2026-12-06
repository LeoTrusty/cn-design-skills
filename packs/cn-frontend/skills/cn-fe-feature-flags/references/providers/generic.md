# cn-fe-feature-flags — provider: generic

Creation checklist:

- type: release | experiment | ops
- owner, purpose, safe default, fail behavior
- remove-by (or review date for ops)
- targeting attributes (privacy-conscious)
- success + guardrail metrics
- evaluation locus: server vs client

Never: permission/entitlement-only flags without a real authz system.
