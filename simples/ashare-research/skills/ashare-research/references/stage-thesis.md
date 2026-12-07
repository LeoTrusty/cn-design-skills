# Stage: thesis

## Requires
brief + sources 已过 checker。

## Steps
1. 读 `brief.md` 摘要与 sources
2. 写 `thesis.md`（摘要为首个 `##`）；可增补 sources.yaml
3. 再跑 check-artifacts --stage thesis 与 check-sources --all
4. `next_stage.py --after thesis` → stop

## Deny
荐股话术、目标价、黑名单 URL、无 high 源却标完成。
