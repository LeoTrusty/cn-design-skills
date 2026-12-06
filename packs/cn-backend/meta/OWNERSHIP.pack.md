# cn-backend ownership

| Concern | Owner skill |
|---------|-------------|
| Orchestration / method | `cn-backend-design` |
| Scope | `cn-backend-requirements-scoping` |
| Capacity / BOTEC | `cn-backend-back-of-the-envelope` |
| DNS / geo / failover routing | `cn-backend-dns` |
| Load balancing / health | `cn-backend-load-balancing` |
| CDN / edge delivery | `cn-backend-content-delivery` |
| API contract / gateway shape | `cn-backend-api-design` |
| Service boundaries / decomp | `cn-backend-service-decomposition` |
| Primary data stores / sharding | `cn-backend-data-storage` |
| Cache strategies | `cn-backend-caching` |
| Object / blob storage | `cn-backend-blob-store` |
| Unique IDs / sequencing | `cn-backend-sequencer` |
| High-write counters | `cn-backend-sharded-counters` |
| Search / inverted index | `cn-backend-distributed-search` |
| Messaging / streams | `cn-backend-messaging-streaming` |
| Scheduled / background jobs | `cn-backend-task-scheduling` |
| Consistency / coordination | `cn-backend-consistency-coordination` |
| Resilience / rate limits / failure | `cn-backend-resilience-failure` |
| Metrics / SLOs / alerting | `cn-backend-observability` |
| High-volume log pipelines | `cn-backend-distributed-logging` |
| Growth / evolution | `cn-backend-scaling-evolution` |
| Diagrams | `cn-backend-architecture-diagram` |

Cross-pack (link, do not copy):

- Client fetch / BFF aggregation UX → `cn-fe-data-fetching` / `cn-mobile-networking`
- Browser trust / XSS → `cn-fe-web-security`
- Agent tools / sandbox → `cn-agent-tool-protocol` / `cn-agent-permissions-sandbox`
