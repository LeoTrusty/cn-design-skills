# 第三方 AI 编程 Skill 参考源码（文章记忆）

> **tier:** unmanaged（笔记 / 外部参考记忆；**非** standing / protocol；默认不进 R0）  
> **kind:** 文章记忆 · lookup 目录  
> **用途:** 本地克隆路径 + GitHub 地址，方便对照学习 / 蒸馏参考；**不是**本仓 claim 真源，也不冒充行为边界。  
> **记录日:** 2026-12-10

## 怎么用

1. 找「某类 AI skill 开源怎么做」→ 先扫本表一句话 + GitHub。  
2. 要翻正文 → 用 **本地路径**（已在同盘 `ai_workflow/` 下）。  
3. 要上游最新 → 用 **GitHub**；本地可能落后。  
4. 学到可蒸馏 claim → 走 `cn-skill-distill` 落到**归属面**；勿把本笔记升格成 protocol。  
5. 对照「cn-ai-dev 外围 / lx 骨架」二次开发 → [`lx-ai-dev-periphery/`](./lx-ai-dev-periphery/README.md)（unmanaged；非 protocol）。

## 目录

| 名称 | 本地路径 | GitHub | 一句话 |
|------|----------|--------|--------|
| **boss-skill** | `/Volumes/WD_BLACK/ai_workflow/boss-skill` | https://github.com/echoVic/boss-skill | 多角色专家小队工作流（PM/架构/前后端/QA/DevOps）；硬质量合同 + 独立 verifier；产物落盘 `.boss/` |
| **arcforge** | `/Volumes/WD_BLACK/ai_workflow/arcforge` | https://github.com/d4rkNinja/arcforge | 可移植架构决策 skills（不变量/失败态/信任边界/ rollout）；`using-forge` 路由与证据 |
| **rstack** | `/Volumes/WD_BLACK/ai_workflow/rstack` | https://github.com/michaelshimeles/rstack | 从隔离 worktree → 结构 → 证据测试 → Greptile 循环到 5/5 的 agent 开发栈 |
| **agent-skills** | `/Volumes/WD_BLACK/ai_workflow/agent-skills` | https://github.com/addyosmani/agent-skills | Addy Osmani 生产级工程 skills；`/spec`→`/plan`→`/build`→`/test`→`/review`→`/ship` 生命周期命令 |
| **BMAD-METHOD** | `/Volumes/WD_BLACK/ai_workflow/BMAD-METHOD` | https://github.com/bmad-code-org/BMAD-METHOD | BMad Method：敏捷 AiDD；Chief of Staff agent + 按复杂度自适应深度（快车道 / 全深度） |

## 远程（origin，SSH 镜像）

| 名称 | `git@` origin |
|------|----------------|
| boss-skill | `git@github.com:echoVic/boss-skill.git` |
| arcforge | `git@github.com:d4rkNinja/arcforge.git` |
| rstack | `git@github.com:michaelshimeles/rstack.git` |
| agent-skills | `git@github.com:addyosmani/agent-skills.git` |
| BMAD-METHOD | `git@github.com:bmad-code-org/BMAD-METHOD.git` |

## 负空间

- 不替代本仓 `cn-skillware` / `cn-ai-dev` / meta distill·evals。  
- 不把第三方 README 长文复制进 protocol / standing。  
- 不进 `STATUS.md`（落盘 ≠ 当前片风险）。
