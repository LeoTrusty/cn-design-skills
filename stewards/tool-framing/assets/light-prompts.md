# 轻输入提示（复制即用）

完整场景见 `docs/scenarios.md`。这里只放最短开口。

## A — 只要 CLI

```text
想做一个本地 Node CLI：根据 git diff 生成中文 commit 建议。
不要 Web UI。希望 npm 可装。先别做 IDE 插件。
```

## B — CLI + companion skill

```text
已有（或将有）一个浏览器自动化 CLI。需要 companion skill，
教 Agent 何时调哪些命令、登录怎么降级。不要做成 SaaS。
```

## C — 纯 skill 产品

```text
团队要一个可安装的 skill：把会议纪要收成带负责人的 action list。
多宿主（Cursor/Claude）。不要先做平台级模块市场。
```

## D — MCP

```text
把内部工单 API 暴露给 Agent：只要 MCP server + 最少工具集。
不要先做 CLI；人类继续用现有网页。
```
