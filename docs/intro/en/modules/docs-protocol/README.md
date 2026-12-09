# cn-docs-protocol

[中文](../../../zh/modules/docs-protocol/README.md) · [Module index](../README.md) · [Stewards overview](../../stewards.md)

> **Source of truth is the steward, not this page.** Tiers / promote / budgets live in [`SKILL.md`](../../../../../stewards/cn-docs-protocol/SKILL.md); here is background, when to use, and where to open.

## Background

AI-coding repos drift into “more docs forever”: READMEs become encyclopedias, drafts get treated as protocol, agents preload the whole tree—fake completion and dual homes rise together.  
Business JTBD, skill-shell design, and the coding loop each have packs. **How managed md is tiered, what enters the default read set, and how budgets shrink** needs its own governance surface.

`cn-docs-protocol` owns that. Success = **smaller read sets, fewer fake completes**—not documentation coverage.

## What it is for

- Label managed md by tier (standing / protocol / unmanaged…); propose promote via the four gates
- Resolve a minimal path table (including `.steward/docs.toml`) and run scaffold / budget checkers
- Emit Changing→Read by intent so you do not preload artifact / intro / all protocol
- Govern how a target repo keeps a **term canon** (admission / reject / anti-bloat; entry bodies live in-repo, not in the steward)

This repo marks `docs/intro/**` as **unmanaged** on purpose: human intro may exist, but it is not default Agent protocol.

## When to use

- Scaffolding docs, deciding whether a human draft should promote, optimizing a fat protocol surface  
- Custom review roots, or “should this page be protocol?”  
- Policy entry when maintaining the publish surface (intro / README / MAP / `.steward`)  

**Do not** use for domain architecture → the matching `cn-*-design`; business framing → [`cn-product`](../product/); skill shell → [`cn-skillware`](../skillware/); day-to-day coding loop → `cn-ai-dev` (it only consumes this surface’s path conventions).

## Where to read

| Read | Path |
|------|------|
| **Entry** | [`SKILL.md`](../../../../../stewards/cn-docs-protocol/SKILL.md) |
| **Light prompts** | [scenarios.md](../../../../../stewards/cn-docs-protocol/docs/scenarios.md) |
| This repo’s path gate | [`.steward/docs.toml`](../../../../../.steward/docs.toml) |
| Directory index | [`stewards/README.md`](../../../../../stewards/README.md) |

Skill id: `cn-docs-protocol` (steward — **not** an installable domain pack).
