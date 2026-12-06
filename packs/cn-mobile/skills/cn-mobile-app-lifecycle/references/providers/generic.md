# cn-mobile-app-lifecycle — provider: generic

| Knob | Starter | Notes |
|------|---------|-------|
| Assume | Process death is normal | Design restore classes |
| Writes | Durable outbox if kill mid-send hurts | Pair offline-sync |
| Resume | Coalesced refetch via remote-state | Avoid storm |
| Background | Promise only what OS allows | OEM kills vary |
| Intents | Persist deferred deep links | Until routed |
