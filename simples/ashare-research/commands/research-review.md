---
description: Independent review verifier pass (requires full artifact+sources checkers green).
argument-hint: <ticker>
---

Load skill `research-review`. Ticker: **$ARGUMENTS**

1. Run check-artifacts --stage review prerequisites + check-sources --all first.
2. If red, stop and fix — do not author review as a soft pass.
3. Apply custom rubric; write review.md; author must not self-grade.
4. next_stage --after review; stop. No investment advice / release without human yes.
