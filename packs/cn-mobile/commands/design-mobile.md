---
description: Run the cn-mobile design loop for RN / Flutter / KMP app architecture.
argument-hint: <app to design, e.g. "offline-first field notes app">
allowed-tools: ["Task", "Skill", "Read", "Write", "Glob", "Grep", "Bash"]
---

Run the mobile design process for: **$ARGUMENTS**

Load `cn-mobile-design` / `cn-mobile-orchestrator`. Quantify cold start, binary size, offline, platform matrix. Invoke `cn-mobile-*` blocks. Use providers `rn` | `flutter` | `kmp` only when named. Link fe mirrors for shared state/perf theory.
