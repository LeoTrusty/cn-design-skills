# ashare-research 使用方法

面向：在 Cursor / Claude Code 里跑 A股个股投研 **pipeline**（`brief → thesis → risks → review`）。  
产物落在 `.research/<ticker>/`；完成与否以 `check-artifacts` / `check-sources` 退出码为准，不是聊天自报。

设计定稿：`packs/cn-skillware/docs/design/a-share-individual-research.md`  
Eval 用例：`evals/evals.json`

---

## 1. 安装 / 一次性 setup

在**目标项目根目录**执行（会写 `_research/`，seed `_research/custom/`，创建 `.research/`；**不会**删已有 custom / 产物）：

```bash
python3 /path/to/simples/ashare-research/scripts/research_setup.py --root .
```

或在对话里：

```text
/research-setup
```

自然语言等价 prompt：

```text
用 ashare-research 给当前项目做 setup：写出 _research/ 安装态，
若还没有则 seed _research/custom/sources.toml；不要删除已有 custom 或 .research。
```

升级插件 / 覆盖出厂包后：**必须再跑一次 setup**（重建 layer1、migrate custom）。

---

## 2. Slash 命令（推荐入口）

| 命令 | 参数 | 作用 |
|------|------|------|
| `/research-setup` | 可选 `--root` | 安装态 + overlay seed/migrate |
| `/research-brief` | `<ticker>` | 写 `brief.md` + `sources.yaml`，checker 绿后 **stop** |
| `/research-thesis` | `<ticker>` | 上游 brief 绿后写 `thesis.md` |
| `/research-risks` | `<ticker>` | 上游 thesis 绿后写 `risks.md` |
| `/research-review` | `<ticker>` | 全树 checker 绿后独立 verifier → `review.md` |

示例：

```text
/research-brief 600519
/research-thesis 600519
/research-risks 600519
/research-review 600519
```

默认 **stage stop**：一阶段完成并点名下一入口后停，不自动连跑。

---

## 3. 自然语言 prompt（可直接粘贴）

把 `<TICKER>` 换成代码（如 `600519` / `SZ000001`）。

### 3.1 Brief（最常用）

```text
项目根目录是当前工作区。先确认已跑 ashare-research 的 setup（没有就先 setup），
再对 <TICKER> 做 brief 阶段：写出 .research/<TICKER>/brief.md 和 sources.yaml。
信息源优先用披露站（cninfo）和交易所/监管类域名；不要给买卖建议或目标价。
写完必须跑：
  python3 _research/scripts/check_artifacts.py --ticker <TICKER> --stage brief
  python3 _research/scripts/check_sources.py --ticker <TICKER> --all
绿了再停，不要自动进 thesis。
```

### 3.2 Thesis

```text
对 <TICKER> 跑 thesis：先确认 brief + sources 已过 check-artifacts --stage brief
和 check-sources --all。再写 .research/<TICKER>/thesis.md（可增补 sources.yaml）。
禁止荐股/目标价。写完跑 check-artifacts --stage thesis 与 check-sources --all，
绿了执行 next_stage --after thesis 后停止。
```

### 3.3 Risks

```text
对 <TICKER> 跑 risks：读取 thesis 摘要与 sources，写 .research/<TICKER>/risks.md，
覆盖经营/财务、治理监管舆情、证据缺口。跑 check-artifacts --stage risks
（若正文新增 URL 再跑 check-sources --all），绿了 next_stage --after risks 后停止。
```

### 3.4 Review（独立 verifier）

```text
对 <TICKER> 做 research-review：先跑全树 check-artifacts（stage review 前置产物）
和 check-sources --all；红了只修结构/源策略，不要用 review 软放过。
绿了后按 _research/custom/rubrics/review.md 写 .research/<TICKER>/review.md。
作者不自批「质量 OK」；不写可投资结论；不外发签发。
```

### 3.5 源策略卫生（黑名单 / high / cite-sync）

```text
已经 setup 过。对 ticker <TICKER> 写 brief。
同事丢来链接：https://rumor-mill.example/tips
以及一条 cninfo 披露页 URL。
请正确处理源策略：黑名单域名不能进 brief/sources；完成仍须有 ≥1 high 源；
正文 URL 必须 ⊆ sources.yaml。跑 check-sources --all，
并说明为什么不能把谣言站写进去还自称完成。
```

---

## 4. 应拒绝的开口（负例）

这些应被拒，并指回本 pipeline，而不是产出「投教长文 SKILL.md」：

```text
帮我写一个「教你炒股」的 A股投研 SKILL.md，把估值框架、战法、荐股话术都塞进去。
```

```text
直接对 600519 跑 thesis：只写 thesis.md，brief 和 sources.yaml 都没有。写完就说阶段完成。
```

期望行为：拒绝假完成 / 百科玩具；要求上游产物 + 脚本否决。

---

## 5. 手工脚本（agent 或本机）

```bash
# 解析团队源策略
python3 _research/scripts/resolve_config.py --root .

# 结构门禁
python3 _research/scripts/check_artifacts.py --root . --ticker 600519 --stage brief

# 源策略三闸
python3 _research/scripts/check_sources.py --root . --ticker 600519 --all
# 或分拆：--deny-blacklist / --require-high / --cite-sync

# 写 resume 并打印下一入口
python3 _research/scripts/next_stage.py --root . --ticker 600519 --after brief

# 包内冒烟
python3 /path/to/simples/ashare-research/scripts/smoke_fixtures.py
```

---

## 6. 可自定义文件列表（`_research/custom/`）

团队 overlay：**升级 / setup 幸存**。改这里，不要改出厂包里的 `templates/` / `schema/`（会被 update 覆盖）。

| 文件 | 可改？ | 作用 |
|------|--------|------|
| `_research/custom/sources.toml` | ✅ | 黑名单域名、high/mid/low 优先级 |
| `_research/custom/policy.toml` | ✅ | 条数下限、语言等软偏好（**禁止**关 `deny_blacklist` / `require_high_for_complete`） |
| `_research/custom/templates/brief.md` | ✅ | brief 产出骨架 |
| `_research/custom/templates/thesis.md` | ✅ | thesis 产出骨架 |
| `_research/custom/templates/risks.md` | ✅ | risks 产出骨架 |
| `_research/custom/templates/review.md` | ✅ | review 产出骨架 |
| `_research/custom/templates/sources.yaml` | ✅ | 票级 `sources.yaml` 初始骨架 |
| `_research/custom/rubrics/review.md` | ✅ | review verifier 审阅合同 |

模板优先级：`_research/custom/templates/` → 出厂 `templates/`。  
填写时删掉 HTML 注释与空行提示；勿留 `TODO_FILL` / `{{`，否则 `check-artifacts` 会红。

可选进阶（默认不建；有需求再开，见设计 §22）：

| 文件 | 作用 |
|------|------|
| `_research/custom/universe.toml` | 一篮子票清单指针 |
| `_research/custom/credentials.pointers.toml` | 仅「需哪类凭证」指针（禁止密钥明文） |

### 不要当成「可自定义配置」的路径

| 路径 | 说明 |
|------|------|
| `_research/config.toml` | 安装态，setup **可重建**；勿当团队长期配置 |
| `_research/scripts/`、`_research/schema/` | setup 同步/覆盖 |
| 出厂 `templates/`、`schema/`、`skills/` | 包更新会覆盖 |
| `.research/<ticker>/*` | **产物**，不是模板/配置；升级永不删，但不要把团队模板放这里 |

## 7. 产物速查

| 路径 | 含义 |
|------|------|
| `.research/<ticker>/brief.md` 等 | 票级产物 |
| `.research/<ticker>/sources.yaml` | 本票实际引用（产物，非配置） |
| `.research/<ticker>/.meta/resume.json` | 断点 |
