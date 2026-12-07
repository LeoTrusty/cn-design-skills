# Runtime surface — generic

Default composition independent of host:

| Surface | Default | Notes |
|---------|---------|-------|
| skills/ | yes | Entry + building skills |
| scripts/ | yes if gates | Checker, evidence, resolve |
| commands/ | optional | Explicit stage/slash entry |
| hooks/ | optional | Mechanical deny Write/Stop |
| bin/ | optional | setup/status CLI |
| agents/ | **no** | Not default; authority/orchestration must justify |

Portable-first: prefer skills+scripts; document hook gaps per host via `cn-sw-host-adapter`.
