---
name: cn-ai-dev-research
description: >
  Run a research/recon/spike track: question → local-first evidence → options →
  promote / no-promote / throw-away. Default stop before production code. Use
  when router type is research.
---

# Research

**Think and evidence first.** Default: do not edit main business paths.

## When

- Router type = research  
- “这方案/文章能不能用”、现状摸底、技术 spike  

## Method

1. **Question** — falsifiable  
2. **Local-first** — code, tests, Map, contracts before blogs  
3. **Search channels preflight** — 本仓 → registry → docs/web；频道不可用 **诚实声明**，勿假装搜过  
4. **Evidence table** — source | finding | confidence | executed?  
5. **Options ≥2** including do-nothing / status-quo  
6. **Adopt | Extend | Compose | Build**（新工具/依赖/助手前必选一）  
   | Signal | Action |
   |--------|--------|
   | Exact match, maintained | **Adopt** |
   | Partial fit | **Extend** / thin wrap |
   | Several weak matches | **Compose** |
   | None suitable | **Build**（仍须有搜证） |
7. **Decision** — `promote` | `no-promote` | `throw-away-spike` + reversal trigger  
8. If promote → hand to `cn-ai-dev-decision-docs` / impl-spec; else **stop**  

Mark unrun checks `UNVERIFIABLE`. Blog ≠ sole authority.

## Required output

1. Research question  
2. Evidence table  
3. Options + recommendation  
4. Promote gate + next recipe (or stop)  
5. Explicit “no main-branch business edits” unless spike sandbox approved  

## Anti-patterns

- Rewriting prod during research  
- Single-blog authority  
- Silent promote of spike code  
- Building custom before Adopt/Extend search  
- Claiming registry coverage when channel unavailable  
- Deep `cn-backend` encyclopedia as “research done”  

## Distill notes

- ECC research playbook; BMAD deep-recon + prototyping promote/drop; arcforge Think-only  
