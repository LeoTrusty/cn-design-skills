# Stage: brief

## Goal
建立标的事实边界与初版证据清单，不写投资结论。

## Steps
1. 确认已 `/research-setup`；`resolve_config.py` 可读
2. 读取模板：`_research/custom/templates/brief.md` → 否则 shipped `templates/brief.md`
3. 写入 `.research/<ticker>/brief.md`（首个 `##` 必须是摘要）
4. 写入 `.research/<ticker>/sources.yaml`（tier 来自 resolved policy，禁止手抬高）
5. 跑：
   - `python _research/scripts/check_artifacts.py --ticker <T> --stage brief`
   - `python _research/scripts/check_sources.py --ticker <T> --all`
6. 绿则 `next_stage.py --ticker <T> --after brief` 并 **stop**

## Deny
黑名单域名、仅 low 源自称完成、正文 URL 未进 sources.yaml。
