是的，用的是 `gh`（不是 glab）。

## 失败点

- 代码侧已完成并推到 `agent/agent/disa-3`（含 `cn-product-gherkin` + evals `iteration-2`）
- `git push`（SSH）成功
- `gh pr create` / REST `POST /pulls` 失败：

```text
403 Resource not accessible by personal access token (createPullRequest)
```

当前环境里的 `GH_TOKEN` 是 fine-grained PAT：能读仓库、能推分支，但**没有 Pull requests: Read and write**，所以建不了 PR。

## 怎么解

任选其一：

1. 给这台机子的 fine-grained PAT 加上 **Pull requests → Read and write**，我再跑一次 `gh pr create`
2. 你本地从 compare 页直接开 PR：https://github.com/LeoTrusty/cn-design-skills/compare/main...agent/agent/disa-3

PR 标题建议：`DISA-3: cn-product 内置 Gherkin Feature 积木`  
PACK=`cn-product`；新建积木=`cn-product-gherkin`；evals 已 scored（iteration-2）。
