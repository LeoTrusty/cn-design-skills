# cn-mobile-app-lifecycle — provider: kmp

Shared policies; platform lifecycle signals via expect/actual.

## Options → APIs

| Generic option | Typical KMP mapping |
|----------------|---------------------|
| Ephemeral accept loss | Platform UI state |
| Saved UI state | Shared minimal snapshot model + platform restore |
| Disk-backed remote cache | Shared repository disk + age |
| Durable outbox | Shared SQLDelight outbox |
| Background task | expect workers (WorkManager / BGTasks) — limited |
| Deferred deep link | Shared intent store; platform delivers URI/push |
| Foreground-only refresh | Shared "onForeground" use-case |

## Platform expectants (high-level)

| Platform | Signal class |
|----------|--------------|
| Android | `ProcessLifecycleOwner` / Activity lifecycle |
| iOS | Scene / app phase |

Do not invent obscure BG APIs; treat background as best-effort and keep durable
writes on disk.

## 平台特有压力

| Surface | Pressure | Design lever |
|---------|----------|--------------|
| Android | ProcessLifecycleOwner ≠ Activity detail | Shared onForeground use-case; platform signals |
| iOS | Scene phase / BGTaskScheduler | Shared outbox; platform quotas |
| KMP | Fake "shared background forever" | Disk intents; honest limits |
| Compose Multiplatform | Shared UI lifecycle ≠ OS BG | expect workers; measure each OS |
| Hybrid | WebView host lifecycle platform-only | Shared session policy; platform WV teardown |

## Fork reminder

Strip ProcessLifecycleOwner/scene phase — persist ladders in `SKILL.md` remain.
