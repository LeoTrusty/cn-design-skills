# cn-mobile-client-state — provider: generic

## Ownership one-liner

Sync + owned by this session's UI ⇒ client state. Async + remote authority ⇒
`cn-mobile-remote-state`. Durable write intent ⇒ `cn-mobile-offline-sync`.

## Placement knobs

| Knob | Starter |
|------|---------|
| Default home | Local widget state |
| Share across siblings | Lift parent before global store |
| Survive kill? | Only if product requires; persist minimal fields |
| Deep-link revive? | Route args hold ids, not object graphs |
| Store hygiene | % keys that are remote DTOs should trend to ~0 |
