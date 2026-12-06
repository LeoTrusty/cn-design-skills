# Feature flags — deep dive

Prefer SKILL.md tables. Mobile-specific decision notes from distill (灰度 / staged
rollout / kill switch interviews).

## Binary lag — default reminder

`100% of new sessions` ≠ `all installed binaries updated`. Old clients keep old
flag branches for months. Plan:

1. Hold 100% long enough across **min-supported** versions.
2. Delete code branches after those versions no longer need them.
3. Deploy.
4. Delete flag definition last.

Overdue report must include **min app version still carrying the branch**.

## Store staged rollout vs in-app flags

| Lever | Good for | Weak at |
|-------|----------|---------|
| Play/App Store staged % | Coarse binary exposure | Fast kill; fine-grained audience |
| In-app release flag | Dark launch, sticky cohort, kill | Useless if binary never contained the path |
| Ops kill switch | Incident stop | Must be tested on supported N versions |

**Default compose:** store staged for binary risk + in-app flag/kill for feature
risk. Neither replaces **server authz**.

## Offline / cold-start evaluation

- **Bundled default + remote refresh** — cold start must decide before first
  interactive for above-fold paths (`cn-mobile-app-lifecycle`).
- Late remote flip that swaps layout → jank / wrong first paint; evaluate early
  or accept flash with reserved layout.
- Money / irreversible paths: **fail closed** on provider error; cosmetic paths
  may fail open to last-known.

## 灰度 interview answers that fail Validate

- "灰度 = AB = 金丝雀" as synonyms — different owners/metrics; name class
  (release / experiment / ops).
- Flag hides button as "permission" — REJECT; entitlements stay server-side
  (`cn-mobile-security`).
- Permanent flags as config DB — move to typed config or accept debt with owner.

## Governance checklist (ship with feature)

Owner, class, safe offline default, remove-by date, guardrail metric, min version
retention, both-variants tested (including kill path).
