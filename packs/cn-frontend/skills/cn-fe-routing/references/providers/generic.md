# cn-fe-routing — provider: generic

## URL partition

| Kind | Put in |
|------|--------|
| Which entity | Path param |
| How it's viewed (tab/filter/page) | Query |
| Ephemeral chrome | Memory |
| Secrets | Never URL |

## Nesting heuristic

Share visual chrome or auth gate → nested layout. Otherwise keep flat.
Avoid parent loaders that block unrelated child paints.
