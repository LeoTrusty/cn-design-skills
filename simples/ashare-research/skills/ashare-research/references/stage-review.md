# Stage: review（verifier）

## Requires
全树 artifacts + sources checker **全绿**。发现结构/黑名单问题 → 退回 checker，不在此「人肉放过」。

## Steps
1. 独立 pass：按 `_research/custom/rubrics/review.md`
2. 写 `review.md`；作者不得自批
3. check-artifacts --stage review
4. next_stage --after review → stop；外发另需人闸（默认关）
