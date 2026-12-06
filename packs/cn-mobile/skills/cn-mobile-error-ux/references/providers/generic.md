# cn-mobile-error-ux — provider: generic

| Knob | Starter | Notes |
|------|---------|-------|
| Blame classes | empty ≠ error ≠ deny ≠ offline ≠ permission | Separate copy/CTA |
| Default | Inline for panels; screen for whole-view deps | |
| Offline writes | Pending ≠ confirmed | Never fake "saved" |
| Permissions | Rationale → settings + degrade | |
| Retry | UI must not double-storm networking | Honor backoff/429 |
