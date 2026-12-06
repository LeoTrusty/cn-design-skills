# cn-fe-web-security — provider: generic

Baseline for apps handling user data:

1. Server authz on every privileged operation.
2. CSP (Report-Only → enforce); prefer nonce SSR or hash static.
3. Avoid string HTML sinks; enable Trusted Types where feasible.
4. Session cookies: Secure + HttpOnly; SameSite strategy documented.
5. No private API keys in frontend bundles or public HTML.
6. CORS is not authorization.
