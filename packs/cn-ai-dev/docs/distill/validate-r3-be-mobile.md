# Validate R3 — BE / Mobile 防飘补强

**PACK=cn-ai-dev** · 加深既有积木 · 直接落地

## Sources

- Local: ECC contract-first/change-impact；arcforge async/migration entry maps；boss evidence-gates；BMAD state matrices；`cn-backend`/`cn-mobile` **link-out only**
- Web: kimi-webbridge SERP **940** URLs；精读 16 篇（OpenAPI drift、CDC、contract testing…）  
  → `_url_clean_be_mobile_r3.json` · `visited-urls-be-mobile-r3.md` · `_read_notes_be_mobile_r3.jsonl`

## Claims

| Claim | Verdict | Landing |
|-------|---------|---------|
| Map 登记 api/event/job/admin/webhook/migration；漏第二路径=缺陷 | ACCEPT | `project-context` + `brownfield-align` |
| 单一机检契约真源；先改 artifact 再实现；两边对着同一边界过 | ACCEPT | context + verification + review |
| Async 五元意图登记（配方不深写） | ACCEPT | context（link backend） |
| 迁移 expand/共存/contract；dual-write 覆盖一切 writer | ACCEPT | context/brownfield/verify（link backend） |
| Mobile：permission / deep-link / sheet-dest vs overlay / lifecycle / offline 一等表面 | ACCEPT | context + brownfield |
| BE vs Mobile 证据菜单分化；planned≠executed | ACCEPT | `verification` |
| L2+ 含契约 SoT；L3 含 migration/dual-write | ACCEPT | `code-review` |
| 吸入 API 选型/lifecycle 矩阵百科 | REJECT | → cn-backend / cn-mobile |
| 强制 Pact/Kafka/Prisma/Greptile | REJECT | tool lock-in |

## Fork test

去掉具体框架名后原则仍成立 → generic OK。

## Negatives

未削弱 R2-FE Surface≠route；未吞 product/delivery；Stress/Pivot 合同仍在编排器。
