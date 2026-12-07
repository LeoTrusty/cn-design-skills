# Packaging — deep dive

## Upgrade sequence

```text
skills update / npm i
    → setup (rebuild layer-1, migrate layer-2)
    → status (warn if install-state drift)
    → never rm layer-3 artifacts
```

## Version sync

If plugin.json, package.json, and VERSION coexist, Tier1 must assert equality (or generate two from one SoT).

## Provenance (optional)

MANIFEST.sha256 / release scripts help marketplace trust; not required for private solo packs.
