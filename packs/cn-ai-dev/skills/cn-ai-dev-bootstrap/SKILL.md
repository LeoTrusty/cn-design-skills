---
name: cn-ai-dev-bootstrap
description: >
  Bootstrap lean greenfield agent/engineering skeleton: AGENTS, CONSTRAINTS, Map
  stub, local check mindset. Deep CI/CD links cn-delivery. If MVP unknown, invoke
  cn-product-design first.
---

# Bootstrap

Minimal **Constitution + Map stub** so agents can work without novel-length docs.

## When

- New repo / empty vertical  
- Greenfield after product handoff (or product invoked first)  

## Seed artifacts

| Artifact | Content |
|----------|---------|
| `AGENTS.md` | Always / Ask-first / Never; non-obvious commands; pitfalls |
| `CONSTRAINTS.md` | Numeric/quality floor; no silent `@ts-ignore`/delete-tests |
| `docs/MAP.md` | 1 beachhead Flow stub + surface rows (应用端+BE as known) |
| Local checks | How to run unit/lint/type — link only |
| ADR index | Empty stub `docs/adr/` optional |

**Do not** paste directory trees, stack laundry lists, or full CI YAML.

If “做不做 / MVP” unclear → **`cn-product-design`** before coding bootstrap features.

## Required output

1. File list created/proposed  
2. Seed Constitution rules  
3. Map stub with at least one `flow-id`  
4. Links: delivery for real pipelines; design packs for architecture  

## Anti-patterns

- Copying another product’s AGENTS wholesale  
- Bootstrap that is a full architecture design  
- Shipping CI platform design here  

## Distill notes

- BMAD project-context; agent-skills constraints; project-context lean roles  
