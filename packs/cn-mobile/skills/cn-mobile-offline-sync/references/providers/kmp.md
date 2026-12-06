# cn-mobile-offline-sync — provider: kmp

Shared outbox + SQLDelight; platform workers execute flush.

## Options → APIs

| Generic option | Typical KMP mapping |
|----------------|---------------------|
| Read-through cache | SQLDelight (or expect DB) + age metadata |
| Outbox write queue | Shared outbox table + flush use-case |
| Inbox / pull merge | Shared merge policy over disk rows |
| Conflict policy | Shared sealed results → platform UX |
| Idempotent mutation | Shared `requestId` in outbox schema |

## Workers

| Concern | Prefer |
|---------|--------|
| Connectivity | expect/actual or shared poll of platform signal |
| Background | Android WorkManager / iOS BG tasks via expect — **limits apply** |
| Main thread | Flush/merge on background dispatcher |

## Share boundary

Shared: schema, outbox FSM, merge policy, request ids.  
Platform: notifications of connectivity, exact BG quotas, UI pending banners.

## 平台特有压力

| Surface | Pressure | Design lever |
|---------|----------|--------------|
| Android | WorkManager ≠ must-complete | Disk outbox + resume; honest OEM limits |
| iOS | BGTasks quotas | Foreground flush; pending≠confirmed UX |
| KMP | Shared merge ≠ shared UI pending | Shared FSM; platform banners |
| Compose Multiplatform | UI share does not share BG workers | expect workers; same outbox schema |
| Hybrid writes | H5 intent without durable native queue | Escalate to outbox if must survive kill |

## Fork reminder

Strip SQLDelight/WorkManager — outbox and conflict choices in `SKILL.md` remain.
