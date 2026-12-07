---
name: cn-product-framing-diagram
description: >
  This skill should be used when drawing a product framing diagram: actors,
  journeys, MVP boundary, handoff targets — not system architecture logos.
---

# Framing diagram

Show **actor → journeys → MVP boundary → handoff packs**. Keep tech boxes out
unless they are product constraints (compliance, must-be-Web, etc.).

## Method

1. One primary view (journey map **or** MVP boundary — not both competing).
   Optional thin tree: product outcome → opportunities → **one** target → a few
   solutions. Do not draw a solution under every opportunity, and do not require
   a full opportunity-solution tree each session.
2. Annotate refused scope **outside** the boundary (names, not clouds).
3. Mark empty/error/deny callouts on the primary activation journey.
4. Arrow to target `cn-*-design` packs.
5. Sync with written decisions (problem sentence, metrics, hypotheses) — diagram
   never invents scope the tables refuse.

## Don't

- Logo salads (Kafka/React/K8s) as product framing.
- Drawing in-scope items that appear only in OOS tables.

## Related

- `cn-product-design` — *orchestrates* when the framing settles
- `cn-product-mvp-cut` · `cn-product-handoff`
