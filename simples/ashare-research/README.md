# ashare-research（MVP）

A股**个股投研 pipeline** skillware 出厂包。设计定稿：`packs/cn-skillware/docs/design/a-share-individual-research.md`。

- 阶段：`brief → thesis → risks → review`（默认 stage stop）
- 产物：`.research/<ticker>/`
- 硬闸：`check-artifacts` + `check-sources`（黑名单 / ≥1 high / cite-sync）
- 团队源策略：`_research/custom/`（升级幸存）

**不是**荐股、行情/下单、「教你炒股」百科 SKILL。

**使用方法与可粘贴 prompt → [`docs/usage.md`](./docs/usage.md)**  
（slash 命令、各阶段自然语言开口、负例、脚本命令）

## 快速开始

```bash
# 在目标项目根目录
python3 /path/to/simples/ashare-research/scripts/research_setup.py --root .

# 冒烟（包内 fixtures）
python3 /path/to/simples/ashare-research/scripts/smoke_fixtures.py
```

对话里最短路径：`/research-setup` → `/research-brief 600519`（完整 prompt 见 usage）。

## 目录

| 路径 | 层 |
|------|----|
| `skills/` `commands/` `scripts/` `templates/` `schema/` | 出厂（可被 update 覆盖） |
| `_research/` | 安装态（setup 重建） |
| `_research/custom/` | overlay（setup **不删**） |
| `.research/<ticker>/` | 产物（**永不 wipe**） |

## 脚本

| Script | 作用 |
|--------|------|
| `research_setup.py` | layer1 + seed/migrate custom |
| `resolve_config.py` | 合并策略 → JSON |
| `check_artifacts.py` | 存在性 / 非空 / 摘要首节 / 无模板残留 |
| `check_sources.py` | `--deny-blacklist` `--require-high` `--cite-sync` 或 `--all` |
| `next_stage.py` | 写 `.meta/resume.json` 并打印下一入口 |

## Host

| Surface | Claude Code | Cursor |
|---------|-------------|--------|
| skills / commands | yes | yes |
| Stop hook | `hooks/` | **gap** — 依赖脚本退出码，勿假装对等 |

## Fixtures

`fixtures/` 含 good + 三类陷阱（黑名单 / 仅 low / cite-sync），供 Tier3 冒烟。
