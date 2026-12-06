# cn-fe-web-security — provider: react

- Prefer React text children over `dangerouslySetInnerHTML`; if needed, sanitize first.
- Next.js: server-only secrets in server modules / Server Actions; never `NEXT_PUBLIC_` for private keys.
- Middleware/Proxy cookie checks are optimistic — DAL/Server Action still authorizes.
