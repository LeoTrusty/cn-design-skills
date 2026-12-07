# Validate R1-P1 — cn-skillware

Corpus: boss continuation-chain + contract-verification；agent-skills three-tier evals；BMAD setup/update；arcforge catalog/VERSION；multi-host adapter spirit.

## Claims → landing

| Claim | Verdict | Landing |
|-------|---------|---------|
| Stage mode default; pipeline/continue is opt-in | ACCEPT | `cn-sw-orchestration` |
| Unverified stage never hands over | ACCEPT | `cn-sw-orchestration` |
| stop-after / retry cap / irreversible need explicit yes | ACCEPT | `cn-sw-orchestration` |
| Inputs checked before stage; missing upstream → say so in artifact | ACCEPT | `cn-sw-orchestration` |
| Tier1 structure free CI; Tier2 lexical routing; Tier3 behavioral costly | ACCEPT | `cn-sw-verification-stack` |
| Tier2 failure usually means fix description, not only eval | ACCEPT | `cn-sw-verification-stack` |
| Prefer script graders for Tier1–2; LLM for Tier3 | ACCEPT | `cn-sw-verification-stack` |
| Trap cases: toy SKILL; prompt-only complete; config/artifact mix | ACCEPT | `cn-sw-verification-stack` |
| After skills update → run setup to sync install-state / migrate custom | ACCEPT | `cn-sw-packaging-release` |
| Version SoT + optional MANIFEST/provenance; Tier1 green before release | ACCEPT | `cn-sw-packaging-release` |
| Channel choice: skills-cli / plugin / npm / hybrid | ACCEPT | `cn-sw-packaging-release` |
| Host matrix with capability gaps (hooks N/A) documented, not faked | ACCEPT | `cn-sw-host-adapter` |
| Generate adapters when hosts≥3; LCM surface for portability | ACCEPT | `cn-sw-host-adapter` |
| agents/ projection is adapter detail, not architecture default | ACCEPT | `cn-sw-host-adapter` |
| Author ≠ sole verifier; checker green before judgment | ACCEPT | `cn-sw-authority-review` |
| Subagent optional — second skill pass often enough | ACCEPT | `cn-sw-authority-review` |
| Fix rounds capped then stop/waive | ACCEPT | `cn-sw-orchestration` + authority |
| Require ECC full persona roster day-1 | REJECT | — |
| Merge runtime checker into Tier3 only | REJECT | keep determinism separate |

## Fork test

Strip Boss/Claude/Cursor/BMAD names → stage-default / tier stack / setup-after-update / no-self-grade still hold → generic. Hook support → host providers.

## Negatives

- Does not steal `cn-ai-dev-code-review` business PR flow  
- Does not make agents/ default  
- Does not replace `cn-sw-determinism-boundary` with eval tiers  
