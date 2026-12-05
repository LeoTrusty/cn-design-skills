# cn-fe-view-composition — provider: generic

## Layer cheat sheet

| Layer | Contains | Must not contain |
|-------|----------|------------------|
| Primitive | Visual/interaction only | Domain fetches |
| Feature island | UI + domain hooks + local error/empty | App-wide routing policy |
| Layout shell | Nav/chrome/outlet | Feature business rules |
| Page | Composes islands for a URL | Deep DS internals |

## Rule of three

Copy twice if needed; on the third similar behavior with stable semantics,
extract with an API shaped by real call sites.
