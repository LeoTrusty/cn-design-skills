# cn-design-skills

与 `system-design-skills` 平级、相互隔离的设计技能家族：**frontend / mobile / agent / backend / delivery / product** 可独立安装的 pack。

## 安装

```bash
# 任选其一（本地路径或日后 git URL）
npx skills add ./packs/cn-frontend
npx skills add ./packs/cn-mobile
npx skills add ./packs/cn-agent
npx skills add ./packs/cn-backend
npx skills add ./packs/cn-delivery
npx skills add ./packs/cn-product
```

Claude Code：

```bash
claude --plugin-dir ./packs/cn-frontend
# 或 marketplace / plugin install，见各 pack 的 README
```

## 结构

| 路径 | 作用 |
|------|------|
| `meta/` | 家族契约、推理环、ownership、skill-distill（**不**计入积木目录） |
| `packs/cn-frontend` | Web 前端设计（正文公共力；栈映射先仅 React） |
| `packs/cn-mobile` | App（generic + rn / flutter / kmp） |
| `packs/cn-agent` | Agent（generic + server / local） |
| `packs/cn-backend` | 后端 / 分布式（generic + aws / azure / gcp） |
| `packs/cn-delivery` | 软件交付 / 平台（CI·晋升·发布·IaC·回滚；scaffold，待 distill 加深） |
| `packs/cn-product` | 产品定范围（问题·假设·指标·MVP·handoff；薄 scaffold） |
| `hosts/` | Cursor 等宿主的薄入口 |

所有对外 skill / 插件名以 **`cn-`** 开头，避免装入全局目录时与上游技能冲突。

## 设计原则

- 推理，不背模板；积木可组合。
- 公共力写在 SKILL 正文 + `providers/generic.md`；栈差异进对应 provider。
- frontend ↔ mobile 重叠概念用 ownership **镜像链接**，不跨包复制长文。
- 分布式容量 / 存储 / 一致性深写归 `cn-backend-*`；客户端 BFF 塑形仍归 FE/Mobile。
- 维护用 `meta/skill-distill`（含 Landing / Fork test）。

## 版本

`0.1.0` — `cn-frontend` / `cn-agent` 正文已按 skill-distill 填充；`cn-mobile` 仍在加深；`cn-backend` 自 `system-design-skills` 迁入并完成 `cn-backend-*` 重命名；`cn-delivery` / `cn-product` 为 scaffold（编排器+积木骨架+overlay）。
