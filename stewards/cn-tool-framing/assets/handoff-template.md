# Tool framing → design handoff（模板）

> **下游真源。** 默认与 `decision-brief.md` 成双件套：会话里 **先摘要、后本表**。  
> 两件同一套 Locked；冲突以本表为准，改范围须同步改摘要。

复制下列块；空白不删行——沉默会被下游发明范围。

```markdown
## Tool framing handoff（下游）

| Field | Content |
|-------|---------|
| Primary class | CLI \| Library/SDK \| MCP \| Agent skill \| Companion skill \| Hook/rule \| Plugin \| other: |
| Compound (if any) | secondary surfaces + order (or N/A) |
| Target orchestrator(s) | e.g. `cn-skillware-design` · if dual: name each + one-line split |
| Locked — problem (solution-free) | |
| Locked — riskiest hypothesis + fail-the-MVP（行为级「不」） | |
| Locked — MVP (2–4) | 1. … 2. … |
| Locked — named OOS | name \| workaround \| revisit trigger |
| Locked — tool metrics | outcome sentence \| num/den/window \| 初值待测? · leading/guardrail |
| Locked — cross-surface alignment (if compound) | names / limits / defaults / error meanings that must match |
| Open questions | question \| owner \| blocking? \| which locked field \| interim only if approved |
| Non-goals for design | explicit; silence ≠ non-goal |
| Preferred hosts / distro (optional) | |
| Optional stable ids | short capability ids for later ai-dev AC bind (or N/A) |
| Altitude | what/why locked here; how stays in target orchestrator(s) |
```
