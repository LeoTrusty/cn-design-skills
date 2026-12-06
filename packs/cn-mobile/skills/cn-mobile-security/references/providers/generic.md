# cn-mobile-security — provider: generic

| Control | Default | Notes |
|---------|---------|-------|
| Authz | Server | Client UI is UX only |
| Tokens at rest | Platform secure storage | Not plaintext prefs |
| Access token TTL | Short | Refresh separately |
| Pinning | Off unless threat model needs | Dual pins + rotation |
| Deep links | Verified app links | Avoid auth via custom scheme |
| Secrets in binary | Forbidden | Public config only |
