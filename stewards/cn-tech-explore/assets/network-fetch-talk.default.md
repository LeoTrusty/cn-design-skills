# Network fetch talk (shipped default · WHAT B)

Agent: follow resolve output. Do **not** mark network `OK` when every attempt failed.

## Steps

1. Read `network_fetch_mode`, `webbridge_skill`, and seed list from resolve.
2. If `network_before` text is non-empty, apply it first (additive; must not say "fail as OK").
3. Apply `network_policy_facts` as standing constraints for this run.
4. **Mode ladder**
   - `webbridge_only` / first leg of `webbridge_then_direct`:
     - Load companion skill named by `webbridge_skill` (default `kimi-webbridge`).
     - Let that skill find/start its daemon (do **not** require explore.toml `webbridge_base`).
     - Session id: `explore-<slug>`; set a human `group_title`.
     - For each seed URL: navigate → read_page / snapshot → extract links matching diverge axes.
     - Daemon/extension unavailable or page unreadable → record error; **do not** write status OK for that attempt.
   - `direct_only` / second leg of `webbridge_then_direct`:
     - HTTP/curl (or host fetch) the seed URL; timeouts → record; no pretend-read.
   - `webbridge_then_direct`: try webbridge first; on failure fall back to direct; if either succeeds, `fetch_method` may be `webbridge`, `direct`, or `mixed`.
5. Write into `channel-report.md` under `## network`:
   - `fetch_method: webbridge|direct|mixed|none`
   - a status token: `OK` | `UNREACHABLE` | `EMPTY_SOURCE` | `CONFIG_ERROR` | `SKIPPED`
6. Never instruct yourself to mark OK when fetch failed. Forbidden by product contract.
