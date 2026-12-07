# cn-delivery distill notes

脚手架已就位。加深顺序建议：

1. `cn-delivery-dora-budget` + `cn-delivery-env-promotion` + `cn-delivery-ci-gates`
2. `cn-delivery-release-strategy` + `cn-delivery-rollback`
3. `cn-delivery-iac` + `cn-delivery-secrets-config`
4. `cn-delivery-progressive-delivery` + `cn-delivery-observability`
5. Providers：GitHub Actions / GitLab CI / Argo / Terraform（按真实项目再加）

入口：`meta/skill-distill` 或本 pack `.cursor/skills/cn-skill-distill`。

## r1（2026-12-07）

| 文件 | 说明 |
|------|------|
| `validate.md` | Triage + Validate + **Landed**（r1 已写入 skill） |
| `sources-r1.md` | 检索通道与候选 host 统计 |
| `visited-urls.md` | 深读 120 页清单 |
| `_url_clean.json` / `_read_notes.jsonl` | 原始候选与摘录（工作文件） |
| `../../meta/evals/` | 最小 eval：trigger 近失 + `xian-dao-jia` 内容断言 |
