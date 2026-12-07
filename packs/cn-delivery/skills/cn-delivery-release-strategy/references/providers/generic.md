# Generic (vendor-neutral)

Default when no orchestrator/cloud is named.

- Prefer **rolling** when capacity is tight and brief N/N+1 is acceptable.
- **Blue-green** only with spare capacity and a healthy, homologous idle env.
- **Canary** requires exit criteria; otherwise it is a slow full rollout — compose progressive-delivery.
- Do not default to the fanciest shape; pick the cheapest that meets blast radius + DORA budgets.
