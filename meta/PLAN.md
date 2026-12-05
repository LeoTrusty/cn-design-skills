# cn-design-skills — scaffold status

> **Status:** Directory scaffold `0.1.0` created beside `system-design-skills`.
> Building-block bodies are **contract-shaped placeholders**; fill via
> `meta/skill-distill` and real project needs.

## Done

- Family `meta/` (contract, loop, trade-offs, ownership, naming, distill)
- Three installable packs: `cn-frontend` / `cn-mobile` / `cn-agent`
- Plugin manifests (Agent Plugins + Claude + Codex marketplace stubs)
- Orchestrators, commands, agents, Cursor distill adapters
- Providers: fe=`generic+react`; mobile=`generic+rn+flutter+kmp`; agent=`generic+server+local`

## Next authorship order

1. `cn-frontend`: deepen `cn-fe-client-state`, `cn-fe-server-state`, `cn-fe-rendering-perf`, `cn-fe-data-fetching`
2. `cn-mobile`: deepen `cn-mobile-runtime-perf`, `cn-mobile-offline-sync`, `cn-mobile-navigation`
3. `cn-agent`: deepen `cn-agent-tool-protocol`, `cn-agent-memory-context`, `cn-agent-permissions-sandbox`
4. Replace empty `meta/evals` cases with multi-turn with-skill vs baseline
