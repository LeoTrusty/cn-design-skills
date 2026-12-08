# 从定稿到 MVP

> 骨架文档。把 `/design-skillware` 的 settled 定稿变成可安装包 + 可跑脚本，而不是停在一篇 SKILL.md。

## 分界

| 阶段 | 工具 | 产出 |
|------|------|------|
| 开口 | 复制 [scenarios.md](../scenarios.md)（架构见 [architecture.md](../architecture.md)） | 需求级输入 |
| 设计 | `cn-skillware` / `/design-skillware` | `docs/design/*.md` 定稿 |
| 实现 scaffold | 按定稿手工或脚本落地（**不必**走 skill-creator 主路径） | 出厂包目录树 |
| 试用 / 评测 | fixtures、evals、真人开口 | smoke + usage |

设计 § 常写明：skill-creator **不进**主工作流；实现阶段可借鉴其 SKILL 写法，但不替代目录三分与脚本硬闸。

## MVP 建议切片（2–4）

与定稿「MVP 2–4」对齐，通常包括：

1. 阶段命令（或等价入口）串起 DAG  
2. 产物根（如 `.research/<id>/`）  
3. `check-*` 脚本否决（结构 ∩ 策略）  
4. `custom/` overlay 升级幸存  

OOS 写进定稿并在 README 复述（不做行情下单、不做百科投教长文等）。

## 推荐出厂树（骨架）

```text
<package>/
  skills/          # 入口 index-only + 薄阶段 skill
  commands/        # /setup + 各 stage
  scripts/         # resolve-config, check-*, setup, next-stage
  templates/       # 出厂默认骨架
  schema/          # dag / sources / policy example
  seed/custom/     # 首次 setup 播种 overlay
  hooks/           # Claude；Cursor 标 gap
  fixtures/        # good + 陷阱
  docs/usage.md    # 产品用法与可粘贴 prompt
  README.md VERSION plugin.json
```

项目侧（setup 后）：

```text
_research/                 # layer1
_research/custom/          # layer2
.research/<id>/            # layer3 artifacts
```

## 落地步骤（清单）

1. [ ] 定稿 status=settled；Pass-1 决策锁不翻盘  
2. [ ] 按 DAG 建 templates + schema  
3. [ ] 实现 check-artifacts / 策略类 check（exit 1=否决，2=usage）  
4. [ ] research-style setup：seed custom、禁删产物  
5. [ ] 入口 skill = index；阶段 references 按需读  
6. [ ] fixtures：至少 1 good + 关键陷阱（黑名单/假完成/夹带…）  
7. [ ] `docs/usage.md`：slash、自然语言 prompt、**可自定义文件列表**  
8. [ ] README 链到 usage；pack GUIDE 链到本页  

## 工作样例

| 定稿 | MVP 包 |
|------|--------|
| `docs/design/a-share-individual-research.md` | `simples/ashare-research/` |
| 用法 | `simples/ashare-research/docs/usage.md` |

```bash
python3 simples/ashare-research/scripts/research_setup.py --root <project>
python3 simples/ashare-research/scripts/smoke_fixtures.py
```

## TODO（骨架待补）

- [ ] 通用「非投研」pipeline 第二样例目录约定  
- [ ] Tier1 CI job 片段（frontmatter / forbidden keys / dag sync）
