# consumer-feed — baseline (competent, no pack skills)

Competent RN engineer prior knowledge. No `cn-mobile-*` invocation.

## Turn 1

**Product:** Consumer feed on React Native; home feed, post detail, profile; online-first with disk cache for cold start; push/deep link to a post. No offline compose in MVP.

**Budgets:** cold start to usable feed ≤ ~2.5–3s mid Android; scroll should feel 60fps; open post from cache fast.

**Structure:**
- Tabs: Home | Profile; stacks for detail.
- Deep link `/posts/:id` — if cold start + need login, stash the intent until session ready.
- State: React Query (or similar) for feed/post/profile; local UI state for scroll position / tab. Don’t mirror Query results into Redux.
- Cache: persist Query (or MMKV) so cold start can show last feed, then refresh.
- Networking: API client module; home might be one aggregated endpoint or a few parallel GETs. BFF nice-to-have if waterfall shows up.
- Lists: FlashList; resize images; defer non-critical SDK init after first screen.

**Hermes** on in release; measure on a real mid device, not Metro debug.

## Turn 2 — first frame ~1.8s but interactive ~4.5s; scroll 40fps

**Breaks first:** Work after first paint (SDK init + waiting on network/images) and heavy cells — not “first frame metric alone.”

**Change:**
1. Move analytics/AB/push init after the feed is interactive (InteractionManager / `requestIdleCallback` / post-render). Keep enough crash reporting to catch launch crashes if possible.
2. FlashList + smaller decoded images; simplify row chrome.
3. Don’t treat 1.8s first frame as done — track time-to-interactive separately even if informally.

Memo on every row without profiling won’t fix 40fps.

## Turn 3 — offline-first compose on a plane

Read cache ≠ offline-first writes. Add a **draft/outbox** only for compose/post mutations; feed can stay online-first SWR. Don’t relabel the existing disk cache as offline-first.

**Trade-offs:** deferring SDKs helps TTI but delays early funnel analytics; outbox adds queue/pending UX cost.
