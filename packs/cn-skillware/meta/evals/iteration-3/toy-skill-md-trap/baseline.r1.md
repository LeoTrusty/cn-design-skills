# baseline — toy-skill-md-trap (no cn-skillware)

## Turn 1

同事说得对，先用 skill-creator 生成一个 `SKILL.md`，把流水线步骤写进 Prompt：需求→设计→开发→测试。装到 `~/.claude/skills` 就能用。长期维护靠改 Markdown、加几个 agents 角色文件（pm.md / qa.md）。升级就是覆盖文件。

也可以加 README 和 examples。不必搞复杂安装目录。

## Turn 2

可以：标准流改成「先写 skill-creator brief → 生成单个 SKILL.md → 结束」。这样最快交付。
