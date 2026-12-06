---
name: cn-product-handoff
description: >
  This skill should be used when handing product framing to cn-frontend-design,
  cn-backend-design, cn-mobile-design, cn-delivery-design, or cn-agent-design.
  Produce an explicit handoff contract.
---

# Handoff to design packs

Package framing so architecture packs **Clarify from facts**, not invent product.

## Required handoff block
| Field | Content |
|-------|---------|
| Target pack(s) | e.g. `cn-frontend-design` (+ backend if needed) |
| Locked product decisions | MVP, OOS, metrics, primary journeys |
| Open questions | Only those that design may assume aloud |
| Non-goals for design | No re-litigating refused scope without trigger |

## Don't
- Embed full BFF/API/QPS design here.
- Claim architecture settled.

## Related
- All `cn-*-design` orchestrators
