# Pack release checklist

- [ ] `plugin.json` / `.claude-plugin/plugin.json` name·version·description 一致
- [ ] 所有 skill 目录名 = frontmatter `name`，且以 `cn-` 开头
- [ ] Component 块有 `providers/generic.md`
- [ ] Orchestrator 路由表只列本 pack 内 skill
- [ ] 跨 pack 引用仅为裸名 + OWNERSHIP 关系，无相对路径
- [ ] `meta/evals/trigger-evals.json` 覆盖 orchestrator vs 单块近邻
- [ ] 蒸馏落地后已跑 `cn-skill-evals`（evals 更新 + with-skill/baseline scored，或显式记跳过理由）
- [ ] README 安装说明可用
